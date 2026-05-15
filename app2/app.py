
# Web App 2: Dashboard Observer Service 

from flask import Flask, render_template_string
import redis

app = Flask(__name__)
cache = redis.Redis(host='redis-db', port=6379, decode_responses=True)

HTML_DASHBOARD = """
<h1>DevOpsHub - Real-time Dashboard</h1>
<p>Total Messages Collected: {{ msg_count }}</p>
<p>Total Website Visits: {{ visits }}</p>
<br>
<button onclick="location.reload()">Refresh Data</button>
"""

@app.route('/')
def dashboard():
    # قراءة البيانات من Redis 
    msg_count = cache.llen('messages')
    visits = cache.get('visit_count') or 0
    return render_template_string(HTML_DASHBOARD, msg_count=msg_count, visits=visits)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)