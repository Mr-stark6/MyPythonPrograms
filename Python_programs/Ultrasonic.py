import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BOARD)

trig =16
echo =18
i=0
GPIO.setup(trig,GPIO.OUT)
GPIO.setup(echo,GPIO.IN)

GPIO.output(trig,False)
print("Initiating...")
time.sleep(2)

print("place the object..")

try:
 while True:
  GPIO.output(trig,True)
  time.sleep(0.00001)
  GPIO.output(trig,False)
		
  while GPIO.input(echo)==0:
   pulse_start=time.time()
			
  while GPIO.input(echo)==1:
   pulse_end=time.time()
			
  pulse_duration = pulse_end - pulse_start
  distance = pulse_duration*17150
  distance = round(distance, 2)
  print(distance)		
  if distance <= 20 and distance >= 5:
   print ("Distance of the Object", distance,"cm")
			
  if distance > 20:
   print ("object far than 20cm")
		
  time.sleep(1)
except KeyboardInterrupt:
 GPIO.cleanup()