import os
from datetime import date, timedelta
from flask import Flask, render_template_string, jsonify
from dotenv import load_dotenv
import requests

load_dotenv()
app = Flask(__name__)
GRAPH_VERSION = os.getenv("GRAPH_API_VERSION", "v23.0")
IG_USER_ID = os.getenv("IG_USER_ID", "").strip()
ACCESS_TOKEN = os.getenv("META_ACCESS_TOKEN", "").strip()

PAGE = """
<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Instagram Growth Assistant</title>
<style>
*{box-sizing:border-box}body{font-family:system-ui,sans-serif;max-width:980px;margin:36px auto;padding:0 18px;background:#f6f7fb;color:#202536}
header,.card{background:white;border:1px solid #e4e7ef;border-radius:14px;padding:20px;margin:14px 0}
h1{margin:0 0 8px}.muted{color:#667085}.grid,.metrics-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px}
.metric{font-size:25px;font-weight:700;overflow-wrap:anywhere}.tag{display:inline-block;background:#eef2ff;padding:5px 9px;border-radius:20px}
button{border:0;border-radius:8px;padding:10px 15px;background:#3448a5;color:white;font-weight:600;cursor:pointer}
button:disabled{opacity:.6;cursor:wait}.metric-box{background:#f7f8fc;border-radius:10px;padding:14px}.metric-box strong{font-size:24px;display:block;margin-top:5px}
.notice{padding:12px;border-radius:8px;background:#f3f4f6;color:#475467;white-space:pre-wrap}.error{background:#fff1f0;color:#9b1c1c}li{margin:8px 0}
</style></head><body>
<header><span class="tag">Organic growth workspace</span><h1>Premium Coal &amp; Firewood</h1><p class="muted">Instagram content planning and account measurement. Review and publish content yourself.</p></header>
<div class="grid">
<div class="card"><div class="muted">Instagram account</div><div class="metric">@premiumcoalandfirewood</div></div>
<div class="card"><div class="muted">Connection status</div><div class="metric" id="connection" style="font-size:20px">Checking…</div></div>
<div class="card"><div class="muted">Today's focus</div><div class="metric" style="font-size:20px">Useful content</div></div></div>
<section class="card"><h2>Instagram account metrics</h2><p class="muted">Live profile information from Meta's official Instagram API.</p>
<button id="refresh" onclick="loadMetrics()">Refresh metrics</button><div id="metrics" class="notice" style="margin-top:14px">Connecting to Instagram…</div></section>
<section class="card"><h2>7-day content plan</h2><ol>{% for item in plan %}<li><b>{{ item.day }}</b> — {{ item.topic }}<br><span class="muted">{{ item.format }} · {{ item.prompt }}</span></li>{% endfor %}</ol></section>
<section class="card"><h2>Growth checklist</h2><ul><li>Post original product, sourcing, packaging and delivery content consistently.</li><li>Use clear calls to action and accurate product information.</li><li>Reply personally to genuine comments and enquiries.</li><li>Review reach, profile visits and engagement weekly.</li><li>Never buy followers or use automated engagement bots.</li></ul></section>
<script>
const labels={username:'Instagram username',followers_count:'Followers',media_count:'Published media'};
async function loadMetrics(){
 const btn=document.getElementById('refresh'),el=document.getElementById('metrics'),status=document.getElementById('connection');
 btn.disabled=true;el.className='notice';el.textContent='Loading live metrics from Meta…';
 try{
  const r=await fetch('/api/account',{cache:'no-store'}),d=await r.json();
  if(!r.ok||d.error){status.textContent='Not connected';el.className='notice error';el.textContent=d.error||'Meta API request failed.';return;}
  status.textContent='Connected';
  const items=Object.entries(d).filter(([k,v])=>labels[k]&&v!==null&&v!==undefined);
  if(!items.length){el.textContent='Connected, but Meta did not return profile metrics for this account.';return;}
  el.className='metrics-grid';
  el.innerHTML=items.map(([k,v])=>'<div class="metric-box"><span class="muted">'+labels[k]+'</span><strong>'+String(v).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))+'</strong></div>').join('');
 }catch(e){status.textContent='Connection issue';el.className='notice error';el.textContent='Could not contact the dashboard. Please try again.';}
 finally{btn.disabled=false;}
}
loadMetrics();
</script></body></html>
"""

def weekly_plan():
    topics = [
        ("Product spotlight", "Photo carousel", "Show one charcoal or firewood product and explain its intended use."),
        ("Behind the scenes", "Reel", "Show safe, real footage of sorting, packing or preparing an order."),
        ("Buyer education", "Carousel", "Explain how buyers can compare grades, moisture and packaging."),
        ("FAQ", "Story", "Answer one real customer question about bulk orders or delivery."),
        ("Quality process", "Reel", "Show a genuine quality-check step; avoid unsupported claims."),
        ("Wholesale offer", "Post", "Describe available products, minimum order details and how to request a quote."),
        ("Community prompt", "Story", "Ask buyers which product or packaging information they need next.")
    ]
    today = date.today()
    return [{"day": (today + timedelta(days=i)).strftime("%a %d %b"),
             "topic": topics[i][0], "format": topics[i][1], "prompt": topics[i][2]}
            for i in range(7)]

@app.get("/")
def index():
    return render_template_string(PAGE, plan=weekly_plan())

@app.get("/api/account")
def account():
    if not IG_USER_ID or not ACCESS_TOKEN:
        return jsonify({"connected": False, "error": "Instagram is not connected yet. Add IG_USER_ID and META_ACCESS_TOKEN in the Render service environment settings."}), 503
    url = f"https://graph.facebook.com/{GRAPH_VERSION}/{IG_USER_ID}"
    try:
        response = requests.get(url, params={"fields": "username,followers_count,media_count"},
                                headers={"Authorization": f"Bearer {ACCESS_TOKEN}"}, timeout=20)
        try:
            data = response.json()
        except ValueError:
            data = {}
        if response.status_code >= 400:
            message = data.get("error", {}).get("message", "Meta API request failed. Check the Instagram user ID, token and permissions.")
            return jsonify({"connected": False, "error": message}), response.status_code
        data["connected"] = True
        return jsonify(data)
    except requests.RequestException:
        app.logger.exception("Meta Graph API request failed")
        return jsonify({"connected": False, "error": "Could not reach Meta Graph API. Please try again."}), 502

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")), debug=False)
