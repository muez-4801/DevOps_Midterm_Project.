
 # Web App 1: Message Collector Service
 
from flask import Flask, request, render_template_string
import redis

app = Flask(__name__)
# الاتصال بـ Redis باستخدام اسم الخدمة كما هو مطلوب في التعليمات
cache = redis.Redis(host='redis-db', port=6379, decode_responses=True)

HTML_FORM = """
<h1>DevOpsHub - Message Collector</h1>
<p>Total Visits: {{ visits }}</p>
<form method="POST" action="/send">
    <input type="text" name="message" placeholder="Enter feedback" required>
    <button type="submit">Send</button>
</form>
"""

@app.route('/')
def index():
    # زيادة عداد الزيارات 
    visits = cache.incr('visit_count')
    return render_template_string(HTML_FORM, visits=visits)

@app.route('/send', methods=['POST'])
def send():
    msg = request.form.get('message')
    # إضافة الرسالة إلى قائمة في Redis 
    cache.rpush('messages', msg)
    return 'Message sent! <a href="/">Go back</a>'

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)