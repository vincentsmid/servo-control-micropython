import socket


HTML = """<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Servo Control</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:system-ui,sans-serif;background:#1a1a2e;color:#fff;
  display:flex;justify-content:center;align-items:center;min-height:100vh}
.panel{background:#16213e;border-radius:16px;padding:32px;width:90%;max-width:360px;
  text-align:center;box-shadow:0 8px 32px rgba(0,0,0,.4)}
h1{font-size:1.4em;margin-bottom:24px;color:#e2e2e2}
.buttons{display:flex;flex-direction:column;gap:12px;margin-bottom:24px}
button{padding:18px;font-size:1.1em;font-weight:600;border:none;border-radius:12px;
  cursor:pointer;transition:transform .1s}
button:active{transform:scale(0.95)}
.fwd{background:#0f3460;color:#fff}
.rev{background:#533483;color:#fff}
.stp{background:#e94560;color:#fff}
.slider-wrap{margin-top:8px}
label{display:block;margin-bottom:8px;font-size:.95em;color:#aaa}
input[type=range]{width:100%;accent-color:#e94560}
.speed-val{font-size:1.3em;margin-top:4px;color:#e94560}
.status{margin-top:16px;font-size:.85em;color:#666}
</style>
</head>
<body>
<div class="panel">
<h1>Servo Control</h1>
<div class="buttons">
  <button class="fwd" onclick="send('forward')">Forward</button>
  <button class="rev" onclick="send('reverse')">Reverse</button>
  <button class="stp" onclick="send('stop')">Stop</button>
</div>
<div class="slider-wrap">
  <label>Speed</label>
  <input type="range" id="speed" min="0" max="100" value="50">
  <div class="speed-val" id="sval">50%</div>
</div>
<div class="status" id="st"></div>
</div>
<script>
const sl=document.getElementById('speed'),sv=document.getElementById('sval'),st=document.getElementById('st');
sl.oninput=()=>{sv.textContent=sl.value+'%'};
function send(cmd){
  st.textContent='Sending...';
  fetch('/'+cmd+'?speed='+sl.value)
    .then(r=>r.text())
    .then(t=>{st.textContent=t})
    .catch(e=>{st.textContent='Error: '+e});
}
</script>
</body>
</html>"""


def start(servo, port=80):
    addr = socket.getaddrinfo('0.0.0.0', port)[0][-1]
    s = socket.socket()
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(addr)
    s.listen(5)
    print('Web server listening on port', port)

    while True:
        cl, cl_addr = s.accept()
        try:
            request = cl.recv(1024).decode('utf-8')
            line = request.split('\r\n')[0] if request else ''
            path = line.split(' ')[1] if len(line.split(' ')) > 1 else '/'

            # Parse speed from query string
            speed = 50
            if '?speed=' in path:
                try:
                    speed = int(path.split('?speed=')[1].split(' ')[0])
                except:
                    speed = 50
                path = path.split('?')[0]

            if path == '/forward':
                servo.forward(speed)
                _send_response(cl, 'OK: forward @ {}%'.format(speed))
            elif path == '/reverse':
                servo.reverse(speed)
                _send_response(cl, 'OK: reverse @ {}%'.format(speed))
            elif path == '/stop':
                servo.stop()
                _send_response(cl, 'OK: stopped')
            else:
                _send_response(cl, HTML, content_type='text/html')
        except Exception as e:
            print('Request error:', e)
        finally:
            cl.close()


def _send_response(cl, body, content_type='text/plain'):
    cl.send('HTTP/1.0 200 OK\r\nContent-Type: {}\r\nAccess-Control-Allow-Origin: *\r\n\r\n'.format(content_type))
    cl.send(body)
