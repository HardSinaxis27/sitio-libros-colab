import subprocess, json, time, os, sys, urllib.request, signal, shutil
import websocket
LABEL = sys.argv[1] if len(sys.argv)>1 else "x"
PORT=9440
URL="https://sheettrainerccslabs.vercel.app/"
prof="/tmp/cdp-p3-%s"%LABEL
shutil.rmtree(prof, ignore_errors=True)
chrome=subprocess.Popen(["google-chrome","--headless=new","--no-sandbox","--hide-scrollbars",
 "--remote-debugging-port=%d"%PORT,"--window-size=360,780","--user-data-dir="+prof,"about:blank"],
 stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
def targets():
    for _ in range(100):
        try:
            d=json.load(urllib.request.urlopen("http://127.0.0.1:%d/json/list"%PORT,timeout=2))
            p=[t for t in d if t.get("type")=="page"]
            if p: return p
        except Exception: pass
        time.sleep(0.25)
    raise SystemExit("sin target")
ws=websocket.create_connection(targets()[0]["webSocketDebuggerUrl"],timeout=120)
_id=[0]; res={}; errs=[]; rid={}; bytes={}
def cmd(m,**p):
    _id[0]+=1; ws.send(json.dumps({"id":_id[0],"method":m,"params":p}))
    while True:
        r=json.loads(ws.recv())
        if r.get("id")==_id[0]:
            if "error" in r: raise RuntimeError(m+": "+json.dumps(r["error"]))
            return r.get("result",{})
        meth=r.get("method")
        if meth=="Network.responseReceived":
            rr=r["params"]["response"]
            res[rr["url"]]={"type":rr.get("resourceType"),"mime":rr.get("mimeType"),"status":rr["status"]}
            rid[r["params"]["requestId"]]=rr["url"]
        elif meth=="Network.loadingFinished":
            u=rid.get(r["params"]["requestId"])
            if u: bytes[u]=bytes.get(u,0)+r["params"].get("encodedDataLength",0)
        elif meth=="Runtime.exceptionThrown":
            errs.append(str(r["params"]["exceptionDetails"].get("text")))
def ev(e): return cmd("Runtime.evaluate",expression=e,returnByValue=True,awaitPromise=True).get("result",{}).get("value")
cmd("Page.enable"); cmd("Runtime.enable"); cmd("Network.enable"); cmd("Performance.enable")
OBS = """
window.__m={lcp:0,cls:0,fcp:0};
try{new PerformanceObserver(function(l){for(const e of l.getEntries()){window.__m.lcp=Math.round(e.startTime);window.__m.lcpEl=(e.element&&(e.element.tagName+'.'+(e.element.className||''))||'')+' '+((e.url||'').split('/').pop());}}).observe({type:'largest-contentful-paint',buffered:true});}catch(e){}
try{new PerformanceObserver(function(l){for(const e of l.getEntries()){if(!e.hadRecentInput)window.__m.cls+=e.value;}}).observe({type:'layout-shift',buffered:true});}catch(e){}
try{new PerformanceObserver(function(l){for(const e of l.getEntries()){if(e.name==='first-contentful-paint')window.__m.fcp=Math.round(e.startTime);}}).observe({type:'paint',buffered:true});}catch(e){}
"""
out={}
for w,h,lab,dpr,cpu in [(360,780,"360",2,4),(1280,900,"1280",1,4)]:
    res.clear(); errs.clear(); rid.clear(); bytes.clear()
    cmd("Emulation.setDeviceMetricsOverride",width=w,height=h,deviceScaleFactor=dpr,mobile=(dpr>1),screenWidth=w,screenHeight=h)
    cmd("Emulation.setCPUThrottlingRate",rate=cpu)
    cmd("Network.setCacheDisabled",cacheDisabled=True)
    cmd("Network.emulateNetworkConditions",offline=False,latency=150,downloadThroughput=int(1.6*1024*1024/8),uploadThroughput=int(750*1024/8),connectionType="cellular4g")
    cmd("Page.addScriptToEvaluateOnNewDocument",source=OBS)
    t0=time.time()
    cmd("Page.navigate",url=URL+"?v="+str(int(time.time())))
    time.sleep(20)
    metrics={m["name"]:m["value"] for m in cmd("Performance.getMetrics")["metrics"]}
    m=json.loads(ev("JSON.stringify(window.__m)") or "{}")
    lt=ev("(function(){try{var e=performance.getEntriesByType('longtask');return e.reduce(function(a,b){return a+Math.max(0,b.duration-50)},0)}catch(x){return null}})()")
    total=round(sum(bytes.values())/1024,1)
    bl=sorted([[round(v/1024,1),k.split('/')[-1][:42]] for k,v in bytes.items()],reverse=True)[:10]
    sizes=json.loads(ev("""JSON.stringify(performance.getEntriesByType('resource').map(function(r){return [r.name.split('/').pop().slice(0,42), Math.round((r.transferSize||0)/1024*10)/10, r.initiatorType]}).sort(function(a,b){return b[1]-a[1]}).slice(0,10))""") or "[]")
    perf=ev("performance.getEntriesByType('resource').length")
    out[lab]={"lcp":m.get("lcp"),"lcpEl":m.get("lcpEl"),"fcp":m.get("fcp"),"cls":round(m.get("cls",0),4),
      "tbt_aprox":lt,"peticiones_network":len(res),"peticiones_perf":perf,
      "peso_kb":total,"peso_wire":bl,
      "recursos_kb":round(metrics.get("ResourceSize",0)/1024,1),
      "dom_nodes":int(metrics.get("Nodes",0)),"errores":errs,"mayores":sizes}
    print(lab, out[lab]["peso_kb"],"KB wire", out[lab]["peticiones_perf"],"req", "LCP",out[lab]["lcp"],"FCP",out[lab]["fcp"],"CLS",out[lab]["cls"],"TBT",lt)
open("/workspace/sitio-oreo/.perf/perf-%s.json"%LABEL,"w").write(json.dumps(out,indent=1,ensure_ascii=False))
print("== mayores 360")
for r in out["360"]["mayores"]: print("  ",r)
print("== mayores 1280")
for r in out["1280"]["mayores"]: print("  ",r)
ws.close(); chrome.send_signal(signal.SIGTERM)
