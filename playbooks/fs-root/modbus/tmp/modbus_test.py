import serial
import time

d = '/dev/ttyAS0'
d = '/dev/ttyUSB0'
s = serial.Serial(d, 9600, timeout=1)

for i in range(3):
    print("Sending test", i)
    s.write(b'HELLO')
    s.flush()
    time.sleep(2)

s.close()
