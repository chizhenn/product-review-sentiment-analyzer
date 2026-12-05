"""
Sentiment Analyzer — run with: python llm_sentiment_analyzer.py
Opens automatically at http://localhost:8080
No pip installs needed.
"""

import json, urllib.request, urllib.error, threading, webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer

HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1.0"/>
<title>Sentiment Analyzer</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=DM+Sans:ital,wght@0,400;0,500;1,400&display=swap');
*{box-sizing:border-box;margin:0;padding:0}
:root{--bg:#f9f8f5;--surface:#fff;--border:#e2e0d8;--border2:#c8c5bb;--text:#1a1916;--muted:#6b6860;--faint:#9c9a93;--g-bg:#e1f5ee;--g-tx:#0f6e56;--g-bar:#1d9e75;--r-bg:#faece7;--r-tx:#993c1d;--r-bar:#d85a30;--a-bg:#faeeda;--a-tx:#854f0b;--a-bar:#ba7517;--b-bg:#e6f1fb;--b-tx:#185fa5;--b-bar:#378add}
@media(prefers-color-scheme:dark){:root{--bg:#1a1916;--surface:#242320;--border:#333129;--border2:#4a4740;--text:#f0ede6;--muted:#a09d96;--faint:#6b6860;--g-bg:#04342c;--g-tx:#9fe1cb;--r-bg:#4a1b0c;--r-tx:#f0997b;--a-bg:#412402;--a-tx:#fac775;--b-bg:#042c53;--b-tx:#85b7eb}}
body{font-family:'DM Sans',sans-serif;background:var(--bg);color:var(--text);font-size:15px;min-height:100vh}
.page{max-width:700px;margin:0 auto;padding:2.5rem 1.25rem 5rem}
h1{font-family:'DM Serif Display',serif;font-size:30px;font-weight:400;margin-bottom:4px}
.sub{font-size:13px;color:var(--muted);margin-bottom:2rem}
.card{background:var(--surface);border:1px solid var(--border);border-radius:14px;padding:1.25rem;margin-bottom:1rem}
.lbl{display:block;font-size:11px;font-weight:500;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);margin-bottom:6px}
input,textarea{width:100%;background:var(--bg);border:1px solid var(--border);border-radius:8px;padding:10px 12px;font-family:'DM Sans',sans-serif;font-size:14px;color:var(--text);outline:none;transition:border-color .15s}
input:focus,textarea:focus{border-color:var(--border2)}
textarea{resize:vertical;min-height:170px;line-height:1.6}
.row{display:flex;gap:8px;margin-bottom:1rem}
.row input{flex:1;margin:0}
.tog{background:var(--surface);border:1px solid var(--border);border-radius:8px;padding:10px 13px;font-size:12px;color:var(--muted);cursor:pointer;white-space:nowrap;font-family:'DM Sans',sans-serif;transition:background .15s}
.tog:hover{background:var(--bg)}.tog.active{border-color:var(--text);color:var(--text)}
.tip{font-size:12px;color:var(--faint);margin-top:6px;line-height:1.5}
.btn{width:100%;padding:12px;background:var(--text);color:var(--surface);border:none;border-radius:12px;font-size:15px;font-weight:500;font-family:'DM Sans',sans-serif;cursor:pointer;display:flex;align-items:center;justify-content:center;gap:8px;transition:opacity .15s;margin-bottom:.75rem}
.btn:hover{opacity:.85}.btn:disabled{opacity:.4;cursor:not-allowed}
.spin{width:14px;height:14px;border:2px solid rgba(255,255,255,.25);border-top-color:#fff;border-radius:50%;animation:sp .7s linear infinite;flex-shrink:0}
@keyframes sp{to{transform:rotate(360deg)}}
.err{font-size:13px;color:var(--r-tx);background:var(--r-bg);border-radius:8px;padding:10px 13px;margin-bottom:.75rem;display:none}
#results{display:none}
.divider{height:1px;background:var(--border);margin:1.25rem 0}
.sec{font-size:11px;font-weight:500;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);margin-bottom:.75rem}
.mgrid{display:grid;grid-template-columns:repeat(5,1fr);gap:8px;margin-bottom:1.25rem}
@media(max-width:500px){.mgrid{grid-template-columns:repeat(3,1fr)}}
.mc{background:var(--bg);border-radius:8px;padding:12px 13px}
.ml{font-size:11px;color:var(--faint);margin-bottom:3px}.mv{font-size:21px;font-weight:500}
.mv.p{color:var(--g-tx)}.mv.n{color:var(--r-tx)}.mv.u{color:var(--a-tx)}
.rlist{display:flex;flex-direction:column;gap:9px;margin-bottom:1.25rem}
.rc{background:var(--surface);border:1px solid var(--border);border-radius:12px;padding:13px 15px}
.rh{display:flex;align-items:flex-start;justify-content:space-between;gap:12px;margin-bottom:7px}
.rn{font-size:11px;font-weight:500;color:var(--faint);text-transform:uppercase;letter-spacing:.05em;padding-top:3px;white-space:nowrap}
.badge{font-size:11px;font-weight:500;padding:3px 10px;border-radius:20px;white-space:nowrap}
.badge.POSITIVE{background:var(--g-bg);color:var(--g-tx)}.badge.NEGATIVE{background:var(--r-bg);color:var(--r-tx)}
.badge.NEUTRAL{background:var(--a-bg);color:var(--a-tx)}.badge.MIXED{background:var(--b-bg);color:var(--b-tx)}
.rt{font-size:13px;font-style:italic;color:var(--muted);line-height:1.6;margin-bottom:7px}
.rs{font-size:13px;color:var(--text);line-height:1.6}
.cf{display:flex;align-items:center;gap:8px;margin-top:9px}
.cfl{font-size:11px;color:var(--faint)}
.cftr{flex:1;height:3px;background:var(--border);border-radius:2px;overflow:hidden}
.cffill{height:100%;border-radius:2px}
.cfp{font-size:11px;font-weight:500;color:var(--muted);min-width:32px;text-align:right}
.ic{background:var(--surface);border:1px solid var(--border);border-radius:14px;padding:18px 20px}
.ih{font-family:'DM Serif Display',serif;font-size:20px;font-weight:400;margin-bottom:12px}
.ib{font-size:14px;line-height:1.85}.ib p+p{margin-top:9px}
.exrow{display:flex;gap:8px;justify-content:flex-end;margin-top:1rem}
.ex{background:none;border:1px solid var(--border);border-radius:8px;padding:7px 14px;font-size:13px;color:var(--muted);cursor:pointer;font-family:'DM Sans',sans-serif}
.ex:hover{background:var(--bg)}
</style>
</head>
<body>
<div class="page">
  <h1>Sentiment Analyzer</h1>
  <p class="sub">Paste product reviews — AI breaks down each one + gives overall insights</p>
  <div class="card">
    <span class="lbl">API Key (ILMU or Gemini)</span>
    <div class="row">
      <input type="password" id="key" placeholder="Enter API Key..." autocomplete="off"/>
      <button class="tog" onclick="toggleKey(this)">Show</button>
    </div>
    <span class="lbl">Model</span>
    <div style="display:flex;gap:8px">
      <button class="tog active" onclick="setModel('ilmu-nemo-nano',this)" style="flex:1">ilmu-nemo-nano</button>
      <button class="tog" onclick="setModel('nemo-super',this)" style="flex:1">nemo-super</button>
      <button class="tog" onclick="setModel('gemini-2.5-flash',this)" style="flex:1">gemini-2.5-flash</button>
    </div>
  </div>
  <div class="card">
    <span class="lbl">Reviews</span>
    <textarea id="reviews" placeholder="Paste reviews here — numbered, blank-line separated, or one per line:

1. Great product, fast shipping!
2. Quality is average, expected better.
3. Item arrived damaged, very disappointed."></textarea>
    <p class="tip">Up to 20 reviews per batch.</p>
  </div>
  <div class="err" id="err"></div>
  <button class="btn" id="btn" onclick="run()">Analyze reviews</button>
  <div id="results">
    <div class="divider"></div>
    <p class="sec">Summary</p>
    <div class="mgrid" id="mgrid"></div>
    <p class="sec">Per-review breakdown</p>
    <div class="rlist" id="rlist"></div>
    <div class="ic">
      <div class="ih">Overall product insights</div>
      <div class="ib" id="ib"></div>
    </div>
    <div class="exrow">
      <button class="ex" onclick="dl('csv')">Export CSV</button>
      <button class="ex" onclick="dl('json')">Export JSON</button>
    </div>
  </div>
</div>
<script>
let model='ilmu-nemo-nano',last=null;
function toggleKey(btn){const k=document.getElementById('key');k.type=k.type==='password'?'text':'password';btn.textContent=k.type==='password'?'Show':'Hide';}
function setModel(m,el){model=m;document.querySelectorAll('.tog').forEach(b=>{if(b.getAttribute('onclick')&&b.getAttribute('onclick').includes('setModel'))b.classList.remove('active')});el.classList.add('active');}
function showErr(msg){const e=document.getElementById('err');e.style.display=msg?'block':'none';e.textContent=msg;}
function parseReviews(raw){const lines=raw.split('\\n'),out=[];let cur='';for(const l of lines){const s=l.trim();if(!s){if(cur.trim())out.push(cur.trim());cur='';}else{const m=s.match(/^\\d+[.)]\\s+(.+)/);if(m){if(cur.trim())out.push(cur.trim());cur=m[1];}else cur+=(cur?' ':'')+s;}}if(cur.trim())out.push(cur.trim());return out.filter(r=>r.length>3).slice(0,20);}
async function run(){
  const apiKey=document.getElementById('key').value.trim();
  const raw=document.getElementById('reviews').value.trim();
  showErr('');
  if(!apiKey){showErr('Enter your ILMU API key.');return;}
  if(!raw){showErr('Paste at least one review.');return;}
  const reviews=parseReviews(raw);
  if(!reviews.length){showErr('No reviews detected.');return;}
  const btn=document.getElementById('btn');
  btn.disabled=true;btn.innerHTML=`<span class="spin"></span>Analyzing ${reviews.length} review${reviews.length>1?'s':''}…`;
  document.getElementById('results').style.display='none';
  try{
    const res=await fetch('/analyze',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({api_key:apiKey,model,reviews})});
    const data=await res.json();
    if(!res.ok)throw new Error(data.error||'Server error');
    last={reviews,data};render(reviews,data);
  }catch(e){showErr(e.message||'Something went wrong.');}
  btn.disabled=false;btn.innerHTML='Analyze reviews';
}
function barColor(s){return{POSITIVE:'var(--g-bar)',NEGATIVE:'var(--r-bar)',NEUTRAL:'var(--a-bar)',MIXED:'var(--b-bar)'}[s]||'var(--muted)';}
function render(reviews,data){
  const{reviews:a,insights:ins}=data;
  const t=reviews.length,pos=ins.positiveCount||0,neg=ins.negativeCount||0,neu=ins.neutralCount||0,mix=ins.mixedCount||0;
  const rate=t>0?Math.round(pos/t*100):0;
  document.getElementById('mgrid').innerHTML=`<div class="mc"><div class="ml">Total</div><div class="mv">${t}</div></div><div class="mc"><div class="ml">Positive</div><div class="mv p">${pos}</div></div><div class="mc"><div class="ml">Negative</div><div class="mv n">${neg}</div></div><div class="mc"><div class="ml">Neutral/mixed</div><div class="mv u">${neu+mix}</div></div><div class="mc"><div class="ml">Positive rate</div><div class="mv ${rate>=60?'p':rate<=35?'n':'u'}">${rate}%</div></div>`;
  document.getElementById('rlist').innerHTML=a.map((item,i)=>{const txt=reviews[i]||'',c=Math.round((item.confidence||.8)*100),prev=txt.length>200?txt.slice(0,200)+'…':txt;return`<div class="rc"><div class="rh"><span class="rn">Review ${item.id}</span><span class="badge ${item.sentiment}">${item.sentiment}</span></div><div class="rt">"${prev}"</div><div class="rs">${item.summary}</div><div class="cf"><span class="cfl">Confidence</span><div class="cftr"><div class="cffill" style="width:${c}%;background:${barColor(item.sentiment)}"></div></div><span class="cfp">${c}%</span></div></div>`;}).join('');
  document.getElementById('ib').innerHTML=(ins.summary||'').split('\\n').filter(p=>p.trim()).map(p=>`<p>${p}</p>`).join('');
  const r=document.getElementById('results');r.style.display='block';r.scrollIntoView({behavior:'smooth',block:'start'});
}
function dl(type){
  if(!last)return;
  const{reviews,data}=last;
  if(type==='csv'){const rows=[['ID','Review','Sentiment','Confidence (%)','Summary'],...data.reviews.map((x,i)=>[x.id,`"${(reviews[i]||'').replace(/"/g,'""')}"`,x.sentiment,Math.round((x.confidence||.8)*100),`"${(x.summary||'').replace(/"/g,'""')}"`])];save('results.csv',rows.map(r=>r.join(',')).join('\\n'),'text/csv');}
  else{save('results.json',JSON.stringify({reviews:data.reviews.map((x,i)=>({...x,text:reviews[i]||''})),insights:data.insights},null,2),'application/json');}
}
function save(name,content,type){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([content],{type}));a.download=name;a.click();}
</script>
</body>
</html>"""


class Handler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass  # silence request logs

    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(HTML.encode())

    def do_POST(self):
        if self.path != "/analyze":
            self.send_response(404)
            self.end_headers()
            return

        length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(length))
        api_key = body.get("api_key", "")
        model = body.get("model", "ilmu-nemo-nano")
        reviews = body.get("reviews", [])

        prompt = f"""You are a product review sentiment analyst. Analyze these {len(reviews)} reviews and return ONLY valid JSON — no markdown, no extra text.

Reviews:
{chr(10).join(f"{i+1}. {r}" for i, r in enumerate(reviews))}

Return exactly:
{{"reviews":[{{"id":1,"sentiment":"POSITIVE or NEGATIVE or NEUTRAL or MIXED","confidence":0.85,"summary":"One sentence explanation"}}],"insights":{{"summary":"2-3 paragraphs: overall trend, what customers praise, what they criticize, final verdict","positiveCount":0,"negativeCount":0,"neutralCount":0,"mixedCount":0}}}}"""

        if "gemini" in model:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
            payload = json.dumps({
                "contents": [{"parts": [{"text": prompt}]}],
                "generationConfig": {"temperature": 0.2, "responseMimeType": "application/json"}
            }).encode()
            req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"}, method="POST")

            try:
                with urllib.request.urlopen(req, timeout=60) as resp:
                    data = json.loads(resp.read())
                content = data["candidates"][0]["content"]["parts"][0]["text"]
                cleaned = content.replace("```json", "").replace("```", "").strip()
                result = json.loads(cleaned)
                self._json(200, result)
            except urllib.error.HTTPError as e:
                msg = e.read().decode()
                try: msg = json.loads(msg).get("error", {}).get("message", msg)
                except: pass
                self._json(e.code, {"error": msg})
            except Exception as e:
                self._json(500, {"error": str(e)})

        else:
            payload = json.dumps({
                "model": model,
                "max_tokens": 2500,
                "temperature": 0.2,
                "messages": [{"role": "user", "content": prompt}]
            }).encode()
            req = urllib.request.Request(
                "https://api.ilmu.ai/v1/chat/completions",
                data=payload,
                headers={"Content-Type": "application/json", "Authorization": f"Bearer {api_key}"},
                method="POST"
            )

            try:
                with urllib.request.urlopen(req, timeout=60) as resp:
                    data = json.loads(resp.read())
                content = data["choices"][0]["message"]["content"]
                cleaned = content.replace("```json", "").replace("```", "").strip()
                result = json.loads(cleaned)
                self._json(200, result)
            except urllib.error.HTTPError as e:
                msg = e.read().decode()
                try: msg = json.loads(msg).get("error", {}).get("message", msg)
                except: pass
                self._json(e.code, {"error": msg})
            except Exception as e:
                self._json(500, {"error": str(e)})

    def _json(self, code, data):
        body = json.dumps(data).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", len(body))
        self.end_headers()
        self.wfile.write(body)

if __name__ == "__main__":
    port = 8080
    server = HTTPServer(("localhost", port), Handler)
    url = f"http://localhost:{port}"
    print(f"\n  Running at {url}")
    print("  Press Ctrl+C to stop\n")
    threading.Timer(1, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n  Stopped.")
