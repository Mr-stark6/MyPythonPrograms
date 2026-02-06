import serial
from time import sleep
import time

#_PULSECOUNT = 0
#_DIR =  int(input("DIRECTION"))
_SWITCH = 1
_DEVICE = "/dev/ttyAMA0" #use ttyAMA0 for using usb serial
_MODE = 5
def motor(_PULSECOUNT , _DIR):
        _TIMEOUT=(_PULSECOUNT*300*2*0.000001)+2
        data = "{:01}".format(_SWITCH)+"{:01}".format(_DIR) +"{:01}".format(_MODE) + "{:06}".format(_PULSECOUNT)
        print(data)
        PORT = serial.Serial( _DEVICE, 9600, timeout=_TIMEOUT)
        PORT.write(data.encode('utf-8'))
        print("sent" , time.time())
        ta = time.time()
        while 1:
               t=time.time()
               if t-ta < _TIMEOUT:
                ack = PORT.read_until()
                if ack == b'OFF\r\n':
                        print('ROTATION COMPLETE')
                        break
                elif ack == b'ON\r\n':
                        print('ROTATING')
               else:
                print("Timed out")
                motor(_PULSECOUNT , _DIR)
                return

while 1:
         x=int(input("Enter the number of rotation  =>  "))
         y=int(input("enter direction"))
         while(1):
           motor(x,y)
           #motor(x,0)
       
         
         
         
         