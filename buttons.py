import machine
import time


BUTTON_SPEED = 75   # default speed for button presses (0-100)
DEBOUNCE_MS = 200   # ignore repeated presses within this window

PIN_FORWARD = 2
PIN_REVERSE = 3
PIN_STOP = 4


class Buttons:

    def __init__(self, servo, fwd_pin=PIN_FORWARD, rev_pin=PIN_REVERSE, stop_pin=PIN_STOP):
        self.servo = servo
        self._last_press = 0

        self.fwd = machine.Pin(fwd_pin, machine.Pin.IN, machine.Pin.PULL_UP)
        self.rev = machine.Pin(rev_pin, machine.Pin.IN, machine.Pin.PULL_UP)
        self.stp = machine.Pin(stop_pin, machine.Pin.IN, machine.Pin.PULL_UP)

        self.fwd.irq(trigger=machine.Pin.IRQ_FALLING, handler=self._btn_forward_irq)
        self.rev.irq(trigger=machine.Pin.IRQ_FALLING, handler=self._btn_reverse_irq)
        self.stp.irq(trigger=machine.Pin.IRQ_FALLING, handler=self._btn_stop_irq)

    def _debounce(self):
        now = time.ticks_ms()
        if time.ticks_diff(now, self._last_press) < DEBOUNCE_MS:
            return False
        self._last_press = now
        return True

    def _btn_forward_irq(self, pin):
        if self._debounce():
            self.servo.forward(BUTTON_SPEED)

    def _btn_reverse_irq(self, pin):
        if self._debounce():
            self.servo.reverse(BUTTON_SPEED)

    def _btn_stop_irq(self, pin):
        if self._debounce():
            self.servo.stop()

    def deinit(self):
        self.fwd.irq(handler=None)
        self.rev.irq(handler=None)
        self.stp.irq(handler=None)
