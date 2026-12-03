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
<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Instagram Growth Assistant</title>
<style>
body{font-family:system-ui,sans-serif;max-width:980px;margin:36px auto;padding:0 18px;background:#f6f7fb;color:#202536}
header,.card{background:white;border:1px solid #e4e7ef;border-radius:14px;padding:20px;margin:14px 0}
h1{margin:0 0 8px}.muted{color:#667085}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px}
.metric{font-size:28px;font-weight:700}.tag{display:inline-block;background:#eef2ff;padding:5px 9px;border-radius:20px}
li{margin:8px 0}a{color:#3448a5}
</style></head><body>
<header><span class="tag">Organic growth workspace</span><h1>Premium Coal &amp; Firewood</h1>
<p class="muted">Instagram content planning and account measurement. Review and publish content yourself.</p></header>
<div class="grid">
<div class="card"><div class="muted">Account</div><div class="metric">@premiumcoalandfirewood</div></div>
<div class="card"><div class="muted">Connection</div><div class="metric" style="font-size:20px">{{ connection }}</div></div>
<div class="card"><div class="muted">Today's focus</div><div class="metric" style="font-size:20px">Useful content</div></div>
</div>
<section class="card"><h2>7-day content plan</h2><ol>{% for item in plan %}<li><b>{{ item.day }}</b> — {{ item.topic }}<br><span class="muted">{{ item.format }} · {{ item.prompt }}</span></li>{% endfor %}</ol></section>
<section class="card"><h2>Account metrics</h2><p class="muted">If official Meta API credentials are configured, load the connected account's available profile metrics.</p>
<button onclick="loadMetrics()">Refresh metrics</button><pre id="metrics">Not loaded yet.</pre></section>
<section class="card"><h2>Growth checklist</h2><ul><li>Post original product, sourcing, packaging and delivery content consistently.</li><li>Use clear calls to action and accurate product information.</li><li>Reply personally to genuine comments and enquiries.</li><li>Review reach, profile visits and engagement weekly.</li><li>Never buy followers or use automated engagement bots.</li></ul></section>
<script>
async function loadMetrics(){const el=document.getElementById('metrics');el.textContent='Loading…';try{const r=await fetch('/api/account');const d=await r.json();el.textContent=JSON.stringify(d,null,2)}catch(e){el.textContent='Could not load metrics: '+e}}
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
    return render_template_string(PAGE, plan=weekly_plan(),
                                  connection="Configured" if IG_USER_ID and ACCESS_TOKEN else "Demo mode")

@app.get("/api/account")
def account():
    if not IG_USER_ID or not ACCESS_TOKEN:
        return jsonify({"mode": "demo", "message": "Set IG_USER_ID and META_ACCESS_TOKEN in .env to connect through the official Meta API."})
    url = f"https://graph.facebook.com/{GRAPH_VERSION}/{IG_USER_ID}"
    try:
        response = requests.get(url, params={
            "fields": "username,followers_count,media_count",
            "access_token": ACCESS_TOKEN
        }, timeout=20)
        data = response.json()
        if response.status_code >= 400:
            return jsonify({"error": data.get("error", {}).get("message", "Meta API request failed"),
                            "details": data}), response.status_code
        return jsonify(data)
    except requests.RequestException as exc:
        return jsonify({"error": str(exc)}), 502

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.getenv("PORT", "5000")), debug=False)
