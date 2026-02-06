import serial
from time import sleep

uart_port = serial.Serial("/dev/ttyAMA0",9600);

while True:
      kk = 'S'
      uart_port.write(kk.encode())
      print("message sent")
      sleep(2)