import machine

import time
from machine import UART

serial = UART(0, baudrate=115200)

serial.init(bits=8, parity=None, stop=1)

while True:
    time.sleep(2)
    serial.write('Sathiskumar')
