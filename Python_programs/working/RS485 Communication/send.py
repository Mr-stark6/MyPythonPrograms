import serial
from time import sleep

serialport2= "/dev/ttyUSB0"
port2 =serial.Serial(serialport2)
while True:
 num = int(input("Enter the number to send =>  ")) #num is the integer need to send.
 x = [int(a) for a in str(num)]
 print(x)
 port2.write(serial.to_bytes(x))
 sleep(1) #minimum one second delay need between two consecutive data transmission.