"""Frozen E13 inference. No fitting or threshold updates."""
import hashlib, json, io, time, threading
from pathlib import Path
import numpy as np
from PIL import Image, ImageOps
ROOT = Path(__file__).resolve().parent
CONFIG = json.loads((ROOT/'data/ensemble_config.json').read_text(encoding='utf-8'))
LABELS = CONFIG['labels']
META = CONFIG['source_models']
MI = np.array([LABELS['material'].index(x.split('_',1)[1].removesuffix('_no_defect').removesuffix('_defect')) for x in LABELS['joint']])
DI = np.array([0 if x.endswith('_no_defect') else 1 for x in LABELS['joint']])
SPANISH = dict(cable='Cable',cardboard='Cartón',glass='Vidrio',hard_plastic='Plástico duro',metal_coated='Metal recubierto',metal_uncoated='Metal sin recubrir',rubber='Caucho',textile='Textil',wood_coated='Madera recubierta',wood_uncoated='Madera sin recubrir',no_defect='Sin defecto',defect='Con defecto')
for j,m,d in zip(LABELS['joint'], MI, DI): SPANISH[j]=SPANISH[LABELS['material'][m]]+' · '+SPANISH[LABELS['defect'][d]]
Image.MAX_IMAGE_PIXELS=25_000_000

def sha256(path):
    with open(path,'rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()

def required(profile):
    return list(CONFIG['profiles'][profile]['schedule'])

def normalize(p,k):
    p=np.asarray(p,dtype=np.float64)
    if p.ndim!=2 or p.shape[1]!=k or not np.isfinite(p).all() or (p<0).any() or not np.allclose(p.sum(1),1,atol=1e-4): raise ValueError('Salida de probabilidades inválida')
    return p/p.sum(1,keepdims=True)

def transform(x,name):
    if name=='identity': v=x
    elif name=='hflip': v=x[:,:,::-1,:]
    elif name=='vflip': v=x[:,::-1,:,:]
    elif name=='rot180': v=np.rot90(x,2,axes=(1,2))
    elif name=='rot90': v=np.rot90(x,1,axes=(1,2))
    elif name=='rot270': v=np.rot90(x,3,axes=(1,2))
    elif name=='transpose': v=x.transpose(0,2,1,3)
    elif name=='antitranspose': v=x.transpose(0,2,1,3)[:,::-1,::-1,:]
    else: raise ValueError(name)
    return np.ascontiguousarray(v)

def unpack(raw,kind,names):
    if kind=='multitask':
        if not isinstance(raw,dict): raw=dict(zip(names,raw))
        if set(raw)!={'material','defect'}: raise ValueError('Salidas E08 incompatibles')
        m=normalize(raw['material'],10); d=np.asarray(raw['defect'],dtype=np.float64).reshape(-1)
        if len(d)!=len(m) or not np.isfinite(d).all() or ((d<0)|(d>1)).any(): raise ValueError('Salida binaria inválida')
        return {'material':m,'defect':np.column_stack([1-d,d])}
    if kind=='material': return {'material':normalize(raw,10)}
    return {'joint':normalize(raw,20)}

def expand(p):
    if 'joint' in p:
        j=p['joint']; return {**p,'material':np.column_stack([j[:,MI==i].sum(1) for i in range(10)]),'defect':np.column_stack([j[:,DI==i].sum(1) for i in range(2)])}
    return p.copy()

def temp_scale(a,T):
    z=np.log(np.clip(a,1e-12,1))/T; z-=z.max(1,keepdims=True); e=np.exp(z); return e/e.sum(1,keepdims=True)

def ensemble(profile,bank):
    cfg=CONFIG['profiles'][profile]; out={}
    for task in ['material','defect']:
        a=sum(r['weight']*bank[r['model'],r['policy']][task] for r in cfg[task]['members'])
        out[task]=temp_scale(normalize(a,len(LABELS[task])),cfg[task]['temperature'])
    j=out['material'][:,MI]*out['defect'][:,DI]; out['joint']=j/j.sum(1,keepdims=True)
    return out

def describe(profile,probs):
    result={}; cfg=CONFIG['profiles'][profile]
    for task,labels in LABELS.items():
        a=normalize(np.asarray(probs[task]).reshape(1,-1),len(labels))[0]; order=np.argsort(-a,kind='stable'); i=int(order[0]); threshold=cfg[task]['threshold']
        result[task]={'label':labels[i],'name':SPANISH[labels[i]],'confidence':float(a[i]),'threshold':threshold,'accepted':bool(threshold is not None and a[i]>=threshold),'probabilities':[{'label':labels[k],'name':SPANISH[labels[k]],'probability':float(a[k])} for k in order]}
    return result

def decode(data):
    with Image.open(io.BytesIO(data)) as im:
        if im.format not in ('JPEG','PNG','WEBP'): raise ValueError('Usa JPG, PNG o WEBP.')
        if im.width*im.height>25_000_000: raise ValueError('Imagen demasiado grande (máximo 25 MP).')
        return ImageOps.exif_transpose(im).convert('RGB')

class Engine:
    def __init__(self,model_dir=ROOT/'models'):
        self.model_dir=Path(model_dir); self.cache={}; self.tf=None; self.lock=threading.Lock(); self.verified={}
    def status(self):
        import importlib.util
        available=importlib.util.find_spec('tensorflow') is not None
        models={m:(self.model_dir/f'{m}.keras').is_file() for m in META}
        return {'tensorflow_installed':available,'models':models,'profiles':{p:available and all(models[m] for m in required(p)) for p in CONFIG['profiles']},'note':'La presencia de archivos no garantiza integridad; SHA-256 se verifica antes de cargar.'}
    def _load(self,m):
        p=self.model_dir/f'{m}.keras'
        if not p.is_file(): raise RuntimeError(f'Falta {m}.keras. Instala el paquete de modelos.')
        stat=p.stat(); key=(stat.st_size,stat.st_mtime_ns)
        if self.verified.get(m)!=key:
            if sha256(p)!=META[m]['model_sha256']: raise RuntimeError(f'El archivo {m}.keras no coincide con la huella de E13.')
            self.verified[m]=key; self.cache.pop(m,None)
        if m in self.cache: return self.cache[m]
        if self.tf is None:
            try: import tensorflow as tf
            except ImportError as e: raise RuntimeError('Instala TensorFlow para analizar imágenes nuevas.') from e
            self.tf=tf
            gpus=tf.config.list_physical_devices('GPU')
            for gpu in gpus:
                try: tf.config.experimental.set_memory_growth(gpu,True)
                except RuntimeError: pass
            tf.keras.mixed_precision.set_global_policy('mixed_float16')
            tf.config.optimizer.set_jit(False)
        tf=self.tf; model=tf.keras.models.load_model(p,compile=False,safe_mode=True); r=META[m]['resolution']
        if tuple(model.input_shape[1:])!=(r,r,3): raise RuntimeError(f'Dimensiones incorrectas en {m}.')
        self.cache[m]=model; return model
    def predict(self,profile,image):
        if profile not in CONFIG['profiles']: raise ValueError('Perfil inválido')
        with self.lock:
            start=time.perf_counter(); bank={}; cfg=CONFIG['profiles'][profile]
            # Keep only the current profile in memory. No training, no external normalization.
            for old in list(self.cache):
                if old not in required(profile): self.cache.pop(old)
            for m in required(profile):
                model=self._load(m); tf=self.tf; r=META[m]['resolution']; x=np.asarray(image.resize((r,r),Image.Resampling.BILINEAR),dtype=np.uint8)[None]
                policies={q['policy'] for t in ('material','defect') for q in cfg[t]['members'] if q['model']==m}
                variants={}
                for t in dict.fromkeys(t for p in sorted(policies) for t in CONFIG['policies'][p]):
                    raw=model(tf.convert_to_tensor(transform(x,t)),training=False)
                    variants[t]=unpack(tf.nest.map_structure(lambda a:a.numpy(),raw),META[m]['kind'],model.output_names)
                for p in policies:
                    ts=CONFIG['policies'][p]; bank[m,p]=expand({h:np.mean([variants[t][h] for t in ts],axis=0) for h in variants['identity']})
            out=ensemble(profile,bank)
            return {'mode':'live','profile':profile,'results':describe(profile,out),'elapsed_ms':round((time.perf_counter()-start)*1000,1),'note':'Tiempo total del motor, incluyendo carga inicial si corresponde. Sin Grad-CAM nuevo.'}
