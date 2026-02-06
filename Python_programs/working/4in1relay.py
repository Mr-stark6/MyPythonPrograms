import RPi.GPIO as GPIO
from time import sleep
relay1=[5,6,12,13]
relay2=[4,17,18,27]
GPIO.setwarnings(False) # Ignore warning for now
GPIO.setmode(GPIO.BCM) # Use physical pin numbering


GPIO.setup(relay2, GPIO.OUT, initial=GPIO.LOW)


while(True):
 x = int(input("Enter the 0 or 1 =>  "))
 if x == 1 :
  GPIO.output(relay2, GPIO.HIGH)
    
 if x == 0 :       
  GPIO.output(relay2, GPIO.LOW)
        