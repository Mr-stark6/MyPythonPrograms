import RPi.GPIO as GPIO
from time import sleep

GPIO.setwarnings(False) # Ignore warning for now
GPIO.setmode(GPIO.BCM) # Use physical pin numbering

GPIO.setup(5, GPIO.OUT, initial=GPIO.HIGH)
GPIO.setup(6, GPIO.OUT, initial=GPIO.HIGH)

while(True):
 x = int(input("Enter the 0 or 1  =>  "))
 if x == 1 :
  GPIO.output(5, GPIO.HIGH)   
  GPIO.output(6, GPIO.HIGH)
  print("ON") 
 if x == 0 :       
  GPIO.output(5, GPIO.LOW)       
  GPIO.output(6, GPIO.LOW)
  print("OFF")     
