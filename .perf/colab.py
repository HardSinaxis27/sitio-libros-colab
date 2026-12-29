import subprocess, json, time, os, urllib.request, signal, sys
import websocket
PORT=int(sys.argv[2]) if len(sys.argv)>2 else 9441
URL=sys.argv[1]
OUT=sys.argv[3] if len(sys.argv)>3 else "/workspace/sitio-oreo/.perf/colab-base.json"
chrome=subprocess.Popen(["google-chrome","--headless=new","--no-sandbox","--hide-scrollbars",
 "--remote-debugging-port=%d"%PORT,"--window-size=360,780","--user-data-dir=/tmp/cdp-cb%d"%PORT,"about:blank"],
 stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
def targets():
    for _ in range(80):
        try:
            d=json.load(urllib.request.urlopen("http://127.0.0.1:%d/json/list"%PORT,timeout=2))
            p=[t for t in d if t.get("type")=="page"]
            if p: return p
        except Exception: pass
        time.sleep(0.25)
    raise SystemExit("sin target")
ws=websocket.create_connection(targets()[0]["webSocketDebuggerUrl"],timeout=120)
_id=[0]; errs=[]
def cmd(m,**p):
    _id[0]+=1; ws.send(json.dumps({"id":_id[0],"method":m,"params":p}))
    while True:
        r=json.loads(ws.recv())
        if r.get("id")==_id[0]:
            if "error" in r: raise RuntimeError(m+": "+json.dumps(r["error"]))
            return r.get("result",{})
        if r.get("method")=="Runtime.exceptionThrown":
            errs.append(str(r["params"]["exceptionDetails"].get("text")))
def ev(e,aw=True): return cmd("Runtime.evaluate",expression=e,returnByValue=True,awaitPromise=aw).get("result",{}).get("value")
cmd("Page.enable"); cmd("Runtime.enable"); cmd("Network.enable")
cmd("Network.setCacheDisabled",cacheDisabled=True)
cmd("Emulation.setDeviceMetricsOverride",width=360,height=780,deviceScaleFactor=2,mobile=True,screenWidth=360,screenHeight=780)
cmd("Emulation.setCPUThrottlingRate",rate=4)
cmd("Network.emulateNetworkConditions",offline=False,latency=150,downloadThroughput=int(1.6*1024*1024/8),uploadThroughput=int(750*1024/8),connectionType="cellular4g")
OBS="""
window.__m={lcp:0,cls:0,fcp:0,long:0};
try{new PerformanceObserver(function(l){for(const e of l.getEntries()){window.__m.lcp=Math.round(e.startTime);}}).observe({type:'largest-contentful-paint',buffered:true});}catch(e){}
try{new PerformanceObserver(function(l){for(const e of l.getEntries()){if(!e.hadRecentInput)window.__m.cls+=e.value;}}).observe({type:'layout-shift',buffered:true});}catch(e){}
try{new PerformanceObserver(function(l){for(const e of l.getEntries()){window.__m.long+=Math.max(0,e.duration-50);}}).observe({type:'longtask',buffered:true});}catch(e){}
try{new PerformanceObserver(function(l){for(const e of l.getEntries()){if(e.name==='first-contentful-paint')window.__m.fcp=Math.round(e.startTime);}}).observe({type:'paint',buffered:true});}catch(e){}
"""
cmd("Page.addScriptToEvaluateOnNewDocument",source=OBS)
t0=time.time()
cmd("Page.navigate",url=URL)
# esperar que exista la seccion
for _ in range(120):
    time.sleep(0.5)
    if ev("!!document.querySelector('#colab .rc-menu-btn')"): break
carga=round((time.time()-t0)*1000)
res={"url":URL,"ms_hasta_seccion":carga}
# peso y peticiones
res["recursos"]=json.loads(ev("JSON.stringify(performance.getEntriesByType('resource').map(function(r){return {n:r.name.split('/').pop().slice(0,42),kb:Math.round((r.transferSize||r.encodedBodySize||0)/102.4)/10,t:r.initiatorType}}))"))
res["peso_kb"]=round(sum(r["kb"] for r in res["recursos"]),1)
res["peticiones"]=len(res["recursos"])
# poner la seccion a la vista y esperar a que aparezca
ev("document.querySelector('#colab').scrollIntoView({behavior:'instant'})")
time.sleep(1.5)
res["clase_win"]=ev("(document.querySelector('#colab .rc-win')||{}).className")
# 1) respuesta del menu de casos de uso
res["ms_menu"]=ev("""(async function(){var b=document.querySelector('#colab .rc-menu-btn');var t=performance.now();b.click();
 return await new Promise(function(r){var i=setInterval(function(){if(b.getAttribute('aria-expanded')==='true'){clearInterval(i);r(Math.round(performance.now()-t));}},16);setTimeout(function(){clearInterval(i);r(-1)},5000)});})()""")
res["longtask_menu"]=round(ev("window.__m.long") or 0)
# 2) elegir un caso y ver cuanto tarda en cambiar el cuaderno
res["ms_ejemplo"]=ev("""(async function(){var b=document.querySelector('#colab .rc-menu-btn');b.click();
 await new Promise(function(r){setTimeout(r,300)});
 var op=document.querySelectorAll('#colab .rc-menu button, #colab .rc-menu li, #colab .rc-tabs button');
 var el=op[3]||op[0]; var antes=document.querySelector('#colab .rc-cur'); var a=antes?antes.textContent:'';
 var t=performance.now(); el.click();
 return await new Promise(function(r){var i=setInterval(function(){var c=document.querySelector('#colab .rc-cur');if(c&&c.textContent!==a){clearInterval(i);r(Math.round(performance.now()-t));}},16);setTimeout(function(){clearInterval(i);r(-1)},8000)});})()""")
# 3) correr el ejemplo
res["ms_run"]=ev("""(async function(){var p=document.querySelector('#colab .rc-play');var t=performance.now();p.click();
 return await new Promise(function(r){var i=setInterval(function(){var s=document.querySelector('#colab .rc-status');if(s&&s.textContent.indexOf('✓')===0){clearInterval(i);r(Math.round(performance.now()-t));}},20);setTimeout(function(){clearInterval(i);r(-1)},20000)});})()""")
res["metricas"]=json.loads(ev("JSON.stringify(window.__m)"))
res["errores"]=errs
res["ms_total"]=round((time.time()-t0)*1000)
print(json.dumps(res,indent=1,ensure_ascii=False))
open(OUT,"w").write(json.dumps(res,indent=1,ensure_ascii=False))
ws.close(); chrome.send_signal(signal.SIGTERM)
