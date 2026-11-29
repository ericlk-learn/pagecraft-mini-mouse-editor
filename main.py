# PageCraft Mini: mouse-first landing page editor demo
# Run: python demo.py then open http://127.0.0.1:8000
from http.server import BaseHTTPRequestHandler, HTTPServer

PAGE = r'''<!doctype html>
<html lang='en'>
<head>
<meta charset='utf-8'>
<title>PageCraft Mini</title>
<style>
body { font-family: system-ui, sans-serif; margin: 0; background: #f8fafc; color: #0f172a; }
#toolbar { padding: 12px; background: #111827; color: white; display: flex; gap: 8px; }
#canvas { max-width: 760px; margin: 24px auto; background: white; padding: 32px; border-radius: 16px; box-shadow: 0 12px 40px #0002; }
[data-editable] { outline: 1px dashed transparent; border-radius: 6px; }
[data-editable]:hover { outline-color: #93c5fd; }
button { cursor: pointer; border: 0; border-radius: 8px; padding: 8px 12px; }
.hero { text-align: center; padding: 48px 12px; }
.cta { background: #4f46e5; color: white; }
</style>
</head>
<body>
<div id='toolbar'>
  <strong>PageCraft Mini</strong>
  <button id='save'>Save locally (0 tokens)</button>
  <span>Click text to select, edit directly. AI is not called.</span>
</div>
<main id='canvas'>
  <section class='hero'>
    <h1 data-editable='true'>Build a landing page with your mouse</h1>
    <p data-editable='true'>No token spend for visual edits. Ask AI only when you explicitly need it.</p>
    <button class='cta' data-editable='true'>Get started</button>
  </section>
</main>
<script>
let selected = null;
document.querySelectorAll('[data-editable]').forEach((el) => {
  el.addEventListener('click', (event) => {
    event.stopPropagation();
    selected = el;
    document.querySelectorAll('[data-editable]').forEach((x) => {
      x.style.outline = '1px dashed transparent';
    });
    el.style.outline = '2px dashed #4f46e5';
  });
});
document.getElementById('save').addEventListener('click', () => {
  localStorage.setItem('pagecraft-mini-html', document.getElementById('canvas').innerHTML);
  alert('Saved locally. No AI tokens used.');
});
const saved = localStorage.getItem('pagecraft-mini-html');
if (saved) document.getElementById('canvas').innerHTML = saved;
</script>
</body>
</html>'''

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(PAGE.encode('utf-8'))

    def log_message(self, *args):
        pass

if __name__ == '__main__':
    print('Open http://127.0.0.1:8000')
    HTTPServer(('127.0.0.1', 8000), Handler).serve_forever()