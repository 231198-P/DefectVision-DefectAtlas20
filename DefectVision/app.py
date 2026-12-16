"""Local-only web app; demo works without TensorFlow or weights."""
import argparse,json,webbrowser,threading,logging,time
from urllib.request import build_opener, ProxyHandler
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from urllib.parse import urlsplit,parse_qs
from engine import ROOT,CONFIG,SPANISH,Engine,describe,decode
CASES={x['case_id']:x for x in json.loads((ROOT/'data/examples.json').read_text(encoding="utf-8"))}
METRICS=json.loads((ROOT/'data/test_metrics.json').read_text(encoding="utf-8"))
MAX_UPLOAD=15*1024*1024
engine=None
LOG=logging.getLogger("DefectVision")
MIME={".html":"text/html; charset=utf-8",".css":"text/css; charset=utf-8",".js":"text/javascript; charset=utf-8",".jpg":"image/jpeg"}
class Handler(BaseHTTPRequestHandler):
    def send(self,data,status=200,mime='application/json; charset=utf-8'):
        if isinstance(data,dict): data=json.dumps(data,ensure_ascii=False,allow_nan=False).encode()
        self.send_response(status); self.send_header('Content-Type',mime); self.send_header('Content-Length',str(len(data))); self.send_header('Cache-Control','no-store'); self.send_header('X-Content-Type-Options','nosniff'); self.end_headers(); self.wfile.write(data)
    def fail(self,msg,status=400): self.send({'error':str(msg)},status)
    def log_message(self, fmt, *args):
        LOG.info(fmt, *args)
    def do_GET(self):
        try: self.route_get()
        except (BrokenPipeError, ConnectionResetError):
            LOG.info("El navegador cerró la conexión.")
        except Exception:
            LOG.exception("Error al servir %s",self.path)
            try: self.fail("Error interno. Revisa DefectVision.log.",500)
            except OSError: pass
    def route_get(self):
        u=urlsplit(self.path); q=parse_qs(u.query); profile=q.get('profile',['light'])[0]
        if u.path=='/health': return self.send({'ok':True,'app':'DefectVision','version':'1.1.0'})
        if u.path=='/favicon.ico': return self.send(b'',204,'image/x-icon')
        if u.path=='/api/status': return self.send({'status':engine.status(),'metrics':METRICS,'labels':SPANISH,'profiles':CONFIG['profiles']})
        if u.path=='/api/examples': return self.send({'cases':[{'id':c['case_id'],'material':SPANISH[c['material']],'defect':SPANISH[c['defect_label']],'stratum':c['stratum']} for c in CASES.values()]})
        if u.path=='/api/example':
            c=CASES.get(q.get('id',[''])[0]);
            if not c or profile not in CONFIG['profiles']: return self.fail('Caso o perfil inválido')
            return self.send({'mode':'archive','profile':profile,'case_id':c['case_id'],'sample_name':c['sample_name'],'image':'/examples/'+c['case_id']+'.jpg','truth':{'material':SPANISH[c['material']],'defect':SPANISH[c['defect_label']]},'results':describe(profile,c['profiles'][profile]),'cams':c['cams'],'note':'Predicciones registradas en la evaluación 16; vista JPEG de la etapa 17. No se ejecutó inferencia sobre la vista previa.'})
        if u.path in ('/','/style.css','/app.js'):
            p=ROOT/'web'/({'/':'index.html'}.get(u.path,u.path[1:]))
        elif u.path.startswith('/examples/') or u.path.startswith('/cams/'):
            parts=u.path.split('/')
            if len(parts)!=3: return self.fail('No disponible',404)
            kind,name=parts[1:]; p=ROOT/'data'/kind/name
            if p.suffix!='.jpg': return self.fail('No disponible',404)
        else: return self.fail('No encontrado',404)
        if not p.is_file(): return self.fail('No encontrado',404)
        return self.send(p.read_bytes(),mime=MIME.get(p.suffix,'application/octet-stream'))
    def do_POST(self):
        u=urlsplit(self.path); profile=parse_qs(u.query).get('profile',['light'])[0]
        if u.path!='/api/predict' or profile not in CONFIG['profiles']: return self.fail('Ruta o perfil inválido',404)
        # Prevent arbitrary cross-origin browser requests to local inference endpoint.
        origin=self.headers.get('Origin'); host=self.headers.get('Host','')
        if origin and origin!='http://'+host: return self.fail('Origen no autorizado',403)
        try:
            size=int(self.headers.get('Content-Length','0'))
            if not 0<size<=MAX_UPLOAD: return self.fail('Tamaño inválido (máximo 15 MB)',413)
            if not engine.status()['profiles'][profile]: return self.fail('Inferencia no disponible: faltan TensorFlow o modelos originales.',503)
            im=decode(self.rfile.read(size)); self.send(engine.predict(profile,im))
        except (ValueError,OSError) as e: self.fail(e)
        except Exception as e: self.fail(f'No se pudo ejecutar la inferencia: {e}',500)

def open_when_ready(url):
    # No system proxy for local health check. Browser launch never blocks HTTP serving.
    opener=build_opener(ProxyHandler({}))
    for _ in range(20):
        try:
            with opener.open(url+'health',timeout=1) as response:
                if response.status==200: break
        except OSError: time.sleep(.2)
    else:
        LOG.error('El servidor no respondió al diagnóstico. Abre el enlace manualmente.')
        return
    try:
        if not webbrowser.open(url): LOG.warning('No se abrió el navegador automáticamente. Copia el enlace.')
    except Exception: LOG.exception('No se pudo abrir el navegador automáticamente.')

def main():
    global engine
    logging.basicConfig(level=logging.INFO,format='%(asctime)s %(levelname)s %(message)s',handlers=[logging.StreamHandler(),logging.FileHandler(ROOT/'DefectVision.log',encoding='utf-8')])
    parser=argparse.ArgumentParser(); parser.add_argument('--port',type=int,default=8765); parser.add_argument('--models',type=Path,default=ROOT/'models'); parser.add_argument('--no-browser',action='store_true'); args=parser.parse_args()
    engine=Engine(args.models)
    server=None
    for port in range(args.port,min(args.port+6,65536)):
        try:
            server=ThreadingHTTPServer(('127.0.0.1',port),Handler)
            break
        except OSError as exc:
            LOG.warning('No se pudo abrir el puerto %s: %s',port,exc)
    if server is None: raise RuntimeError('No se pudo abrir un puerto local. Revisa DefectVision.log.')
    url=f'http://127.0.0.1:{server.server_port}/'
    print('DefectVision 1.1.0 — '+url,flush=True)
    print('Mantén abierta esta ventana. Ctrl+C para cerrar.',flush=True)
    print('Diagnóstico: '+url+'health',flush=True)
    if not args.no_browser: threading.Thread(target=open_when_ready,args=(url,),daemon=True).start()
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()
if __name__=='__main__': main()
