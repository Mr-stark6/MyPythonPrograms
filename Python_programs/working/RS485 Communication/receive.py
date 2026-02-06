import serial
from time import sleep
import binascii
serialport2= "/dev/ttyUSB1"
port2 =serial.Serial(serialport2)
while True:
 if port2.inWaiting()>0:
  data=[]
  x=[]
  while port2.inWaiting()>0:   
   data.append(binascii.hexlify((port2.read())))
  x=data
  for i in range(len(data)):
   x[i] = data[i]
   x[i] = int(x[i], 16)
  print(data)
  l=len(data)
  y=0
  for i in range(len(data)):
   l=l-1
   y=(x[l]*(10**i))+y
  print(y)
 else :
  print("No Response")
  sleep(1)