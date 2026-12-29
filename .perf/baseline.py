import subprocess, json, time, os, urllib.request, signal, sys
import websocket
PORT=9431
URL="https://hardsinaxis27.github.io/sitio-libros-colab/"
chrome=subprocess.Popen(["google-chrome","--headless=new","--no-sandbox","--hide-scrollbars",
 "--remote-debugging-port=%d"%PORT,"--window-size=360,780","--user-data-dir=/tmp/cdp-perf","about:blank"],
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
ws=websocket.create_connection(targets()[0]["webSocketDebuggerUrl"],timeout=90)
_id=[0]; reqs={}; errs=[]
def cmd(m,**p):
    _id[0]+=1; ws.send(json.dumps({"id":_id[0],"method":m,"params":p}))
    while True:
        r=json.loads(ws.recv())
        if r.get("id")==_id[0]:
            if "error" in r: raise RuntimeError(m+": "+json.dumps(r["error"]))
            return r.get("result",{})
        meth=r.get("method")
        if meth=="Network.responseReceived":
            rr=r["params"]["response"]; reqs[rr["url"]]={"t":rr.get("resourceType"),"st":rr["status"]}
        elif meth=="Network.loadingFinished":
            u=r["params"].get("requestId"); 
        elif meth=="Runtime.exceptionThrown":
            errs.append(str(r["params"]["exceptionDetails"].get("text")))
def ev(e): return cmd("Runtime.evaluate",expression=e,returnByValue=True,awaitPromise=True).get("result",{}).get("value")
cmd("Page.enable"); cmd("Runtime.enable"); cmd("Network.enable"); cmd("Performance.enable")
OBS = """
window.__m={lcp:0,cls:0,lt:0,fcp:0};
try{new PerformanceObserver(function(l){for(const e of l.getEntries()){window.__m.lcp=Math.round(e.startTime);}}).observe({type:'largest-contentful-paint',buffered:true});}catch(e){}
try{new PerformanceObserver(function(l){for(const e of l.getEntries()){if(!e.hadRecentInput)window.__m.cls+=e.value;}}).observe({type:'layout-shift',buffered:true});}catch(e){}
try{new PerformanceObserver(function(l){for(const e of l.getEntries()){if(e.name==='first-contentful-paint')window.__m.fcp=Math.round(e.startTime);}}).observe({type:'paint',buffered:true});}catch(e){}
"""
out={}
for w,h,lab,cpu in [(360,780,"360",4),(1280,900,"1280",4)]:
    reqs.clear(); errs.clear()
    cmd("Emulation.setDeviceMetricsOverride",width=w,height=h,deviceScaleFactor=2,mobile=True,screenWidth=w,screenHeight=h)
    cmd("Emulation.setCPUThrottlingRate",rate=cpu)
    cmd("Network.emulateNetworkConditions",offline=False,latency=150,downloadThroughput=int(1.6*1024*1024/8),uploadThroughput=int(750*1024/8),connectionType="cellular4g")
    cmd("Page.addScriptToEvaluateOnNewDocument",source=OBS)
    t0=time.time()
    cmd("Page.navigate",url=URL+"?v="+str(int(time.time())))
    time.sleep(22)
    metrics={m["name"]:m["value"] for m in cmd("Performance.getMetrics")["metrics"]}
    m=json.loads(ev("JSON.stringify(window.__m)"))
    # TBT aproximado: suma de tareas largas
    lt=ev("(function(){try{var e=performance.getEntriesByType('longtask');return e.reduce(function(a,b){return a+Math.max(0,b.duration-50)},0)}catch(x){return null}})()")
    out[lab]={"lcp":m.get("lcp"),"fcp":m.get("fcp"),"cls":round(m.get("cls",0),4),"tbt_aprox":lt,
      "peticiones":len(reqs),
      "peso_kb":round(metrics.get("TransferSize",0)/1024,1),
      "recursos_kb":round(metrics.get("ResourceSize",0)/1024,1),
      "dom_nodes":int(metrics.get("Nodes",0)),
      "errores":errs,
      "top_pesos":sorted([(round(v.get("kb",0),1),k) for k,v in {} ])}
    # peso por recurso
    try:
        sizes=json.loads(ev("JSON.stringify(performance.getEntriesByType('resource').map(function(r){return [r.name.split('/').pop().slice(0,40), Math.round((r.transferSize||0)/1024*10)/10, r.initiatorType]}).sort(function(a,b){return b[1]-a[1]}).slice(0,12))"))
    except Exception:
        sizes=[]
    out[lab]["mayores"]=sizes
    out[lab]["total_peticiones_perf"]=ev("performance.getEntriesByType('resource').length")
print(json.dumps(out,indent=1,ensure_ascii=False))
open("/workspace/sitio-oreo/.perf/baseline.json","w").write(json.dumps(out,indent=1,ensure_ascii=False))
ws.close(); chrome.send_signal(signal.SIGTERM)
