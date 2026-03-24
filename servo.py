import machine


class Servo:
    # Continuous rotation duty cycles (for 50Hz PWM, 16-bit)
    FULL_SPEED_FWD = 6553   # ~2.0ms pulse
    FULL_SPEED_REV = 3276   # ~1.0ms pulse
    NEUTRAL = 4915          # ~1.5ms pulse (stop)

    def __init__(self, pin=15, limit_pin=18):
        self.pwm = machine.PWM(machine.Pin(pin))
        self.pwm.freq(50)
        self.pwm.duty_u16(self.NEUTRAL)
        self.limit = machine.Pin(limit_pin, machine.Pin.IN, machine.Pin.PULL_UP)
        self._running = False
        # Hardware IRQ: immediately stop servo when limit switch is pressed
        self.limit.irq(trigger=machine.Pin.IRQ_FALLING, handler=self._limit_irq)

    def _limit_irq(self, pin):
        self.pwm.duty_u16(self.NEUTRAL)
        self._running = False

    def limit_pressed(self):
        return self.limit.value() == 0

    def forward(self, speed=50):
        """Spin forward. speed: 0-100."""
        speed = max(0, min(100, speed))
        duty = int(self.NEUTRAL + (self.FULL_SPEED_FWD - self.NEUTRAL) * speed / 100)
        self.pwm.duty_u16(duty)
        self._running = True

    def reverse(self, speed=50):
        """Spin reverse. speed: 0-100."""
        speed = max(0, min(100, speed))
        duty = int(self.NEUTRAL - (self.NEUTRAL - self.FULL_SPEED_REV) * speed / 100)
        self.pwm.duty_u16(duty)
        self._running = True

    def stop(self):
        self.pwm.duty_u16(self.NEUTRAL)
        self._running = False

    def deinit(self):
        self.limit.irq(handler=None)
        self.pwm.deinit()
