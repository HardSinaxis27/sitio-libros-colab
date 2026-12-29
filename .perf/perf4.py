import subprocess, json, time, os, sys, urllib.request, signal, shutil, statistics
import websocket
WIDTH = int(sys.argv[1]); PASSES = int(sys.argv[2]) if len(sys.argv)>2 else 3
URL="https://sheettrainerccslabs.vercel.app/"
PORT=9460 if WIDTH==360 else 9461
H = 780 if WIDTH==360 else 900
DPR = 2 if WIDTH==360 else 1
prof="/tmp/cdp-p4-%d"%WIDTH
shutil.rmtree(prof, ignore_errors=True)
chrome=subprocess.Popen(["google-chrome","--headless=new","--no-sandbox","--hide-scrollbars",
 "--remote-debugging-port=%d"%PORT,"--window-size=%d,%d"%(WIDTH,H),"--user-data-dir="+prof,"about:blank"],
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
_id=[0]; rid={}; bytes={}
def cmd(m,**p):
    _id[0]+=1; ws.send(json.dumps({"id":_id[0],"method":m,"params":p}))
    while True:
        r=json.loads(ws.recv())
        if r.get("id")==_id[0]:
            if "error" in r: raise RuntimeError(m+": "+json.dumps(r["error"]))
            return r.get("result",{})
        meth=r.get("method")
        if meth=="Network.responseReceived":
            rid[r["params"]["requestId"]]=r["params"]["response"]["url"]
        elif meth=="Network.loadingFinished":
            u=rid.get(r["params"]["requestId"])
            if u: bytes[u]=bytes.get(u,0)+r["params"].get("encodedDataLength",0)
def ev(e): return cmd("Runtime.evaluate",expression=e,returnByValue=True,awaitPromise=True).get("result",{}).get("value")
cmd("Page.enable"); cmd("Runtime.enable"); cmd("Network.enable")
OBS = """
window.__m={lcp:0,cls:0,fcp:0};
try{new PerformanceObserver(function(l){for(const e of l.getEntries()){window.__m.lcp=Math.round(e.startTime);window.__m.lcpEl=(e.element&&(e.element.tagName+'.'+(e.element.className||''))||'')+' '+((e.url||'').split('/').pop());}}).observe({type:'largest-contentful-paint',buffered:true});}catch(e){}
try{new PerformanceObserver(function(l){for(const e of l.getEntries()){if(!e.hadRecentInput)window.__m.cls+=e.value;}}).observe({type:'layout-shift',buffered:true});}catch(e){}
try{new PerformanceObserver(function(l){for(const e of l.getEntries()){if(e.name==='first-contentful-paint')window.__m.fcp=Math.round(e.startTime);}}).observe({type:'paint',buffered:true});}catch(e){}
"""
cmd("Emulation.setDeviceMetricsOverride",width=WIDTH,height=H,deviceScaleFactor=DPR,mobile=(DPR>1),screenWidth=WIDTH,screenHeight=H)
cmd("Emulation.setCPUThrottlingRate",rate=4)
cmd("Network.setCacheDisabled",cacheDisabled=True)
cmd("Network.emulateNetworkConditions",offline=False,latency=150,downloadThroughput=int(1.6*1024*1024/8),uploadThroughput=int(750*1024/8),connectionType="cellular4g")
cmd("Page.addScriptToEvaluateOnNewDocument",source=OBS)
runs=[]
for i in range(PASSES):
    rid.clear(); bytes.clear()
    cmd("Page.navigate",url=URL+"?v=%d"%int(time.time()*1000))
    time.sleep(16)
    m=json.loads(ev("JSON.stringify(window.__m)") or "{}")
    kb=round(sum(bytes.values())/1024,1)
    runs.append({"lcp":m.get("lcp"),"fcp":m.get("fcp"),"cls":round(m.get("cls",0),4),"kb":kb,"lcpEl":m.get("lcpEl")})
    print(WIDTH, "pasada",i+1, runs[-1], flush=True)
lcp=statistics.median([r["lcp"] for r in runs]); fcp=statistics.median([r["fcp"] for r in runs])
print("MEDIANA", WIDTH, "LCP", lcp, "FCP", fcp, "KB", statistics.median([r["kb"] for r in runs]))
open("/workspace/sitio-oreo/.perf/medianas-%d.json"%WIDTH,"w").write(json.dumps({"width":WIDTH,"runs":runs,"lcp_mediana":lcp,"fcp_mediana":fcp},indent=1,ensure_ascii=False))
ws.close(); chrome.send_signal(signal.SIGTERM)
