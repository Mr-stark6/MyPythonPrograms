import RPi.GPIO as GPIO
from time import sleep

GPIO.setwarnings(False) # Ignore warning for now
GPIO.setmode(GPIO.BCM) # Use physical pin numbering

GPIO.setup(6, GPIO.IN)
i=0
y=2
while(True):
 x=GPIO.input(6)
 
 if(x!=y):
  i+=1
  r=(i-1)/16
  print(r)
  y=x
  if((i-1)%16 == 0):
   print("\n\n{} Rotation Complete\n\n".format(r))