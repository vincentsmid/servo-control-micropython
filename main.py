import network
import time

SSID = 'PicoServo'

# Brief window to interrupt with Ctrl-C before server starts
print('Starting in 2s... Ctrl-C to cancel')
time.sleep(2)

try:
    ap = network.WLAN(network.AP_IF)
    ap.active(False)
    time.sleep(0.1)
    try:
        ap.config(essid=SSID, security=0)      # MicroPython >= 1.22
    except TypeError:
        ap.config(essid=SSID, authmode=0)       # MicroPython < 1.22
    ap.active(True)
    while not ap.active():
        time.sleep(0.1)
    print('AP active!')
    print('Connect and open http://{}'.format(ap.ifconfig()[0]))

    from servo import Servo
    from buttons import Buttons
    import web_server
    servo = Servo(pin=15)
    buttons = Buttons(servo)
    web_server.start(servo)
except Exception as e:
    print('ERROR:', e)
