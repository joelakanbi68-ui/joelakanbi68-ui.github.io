"""Run from This computer in Thonny. Never replace the Pico's main.py."""
from machine import Pin
import sys
import select
import time

red, green, blue, buzzer = [Pin(n, Pin.OUT, value=0) for n in (2, 3, 4, 14)]
buttons = [Pin(n, Pin.IN, Pin.PULL_UP) for n in (10, 11, 12, 13)]
poll = select.poll()
poll.register(sys.stdin, select.POLLIN)
now = time.ticks_ms()
stable = [b.value() for b in buttons]
raw = stable[:]
changed = [now] * 4
last = None
beep = now
hello = time.ticks_add(now, -1000)
buf = ''
try:
    while True:
        now = time.ticks_ms()
        if time.ticks_diff(now, hello) >= 1000:
            print('MW1 READY')
            hello = now
        for _ in range(64):
            if not poll.poll(0):
                break
            ch = sys.stdin.read(1)
            if ch in ('\r', '\n'):
                if buf in ('MW1 R0','MW1 R1','MW1 G0','MW1 G1'):
                    last = now
                    red.value(int(buf[4] == 'R'))
                    green.value(int(buf[4] == 'G'))
                    blue.value(int(buf[5]))
                elif buf == 'MW1 BEEP' and last is not None:
                    beep = time.ticks_add(now, 180)
                elif buf == 'MW1 OFF':
                    last = None
                buf = ''
            elif len(buf) < 32:
                buf += ch
        if last is None or time.ticks_diff(now, last) > 4000:
            last = None
            red.off()
            green.off()
            blue.off()
        buzzer.value(int(last is not None and time.ticks_diff(beep, now) > 0))
        for j, button in enumerate(buttons):
            level = button.value()
            if level != raw[j]:
                raw[j], changed[j] = level, now
            if level != stable[j] and time.ticks_diff(now, changed[j]) >= 30:
                stable[j] = level
                if not level and last is not None:
                    print('MW1 B' + str(j + 1))
        time.sleep_ms(5)
finally:
    for pin in (red, green, blue, buzzer):
        pin.off()
