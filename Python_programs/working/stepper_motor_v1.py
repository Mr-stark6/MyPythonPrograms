import RPi.GPIO as GPIO # Import Raspberry Pi GPIO library
from time import sleep # Import the sleep function from the time module


GPIO.setwarnings(False) # Ignore warning for now
GPIO.setmode(GPIO.BCM) # Use physical pin numbering

GPIO.setup(17, GPIO.OUT, initial=GPIO.LOW) 
delay=0.0005
try:
    while(True):
        x = int(input("Enter the number of steps  =>  "))
        
        if x > 0 :
            GPIO.setup(27, GPIO.OUT, initial=GPIO.HIGH)
            
            count = x
            while (count > 0): 
                GPIO.output(17, GPIO.HIGH)
                sleep(delay)
                GPIO.output(17, GPIO.LOW) 
                print('pulse count ' + str(count))
                sleep(delay)
                count -= 1
        
        if x < 0 :
            GPIO.setup(27, GPIO.OUT, initial=GPIO.HIGH)
            count = x
            while (count < 0): 
                GPIO.output(17, GPIO.HIGH)
                sleep(delay)
                GPIO.output(17, GPIO.LOW) 
                print('pulse count ' + str(count))
                sleep(delay)
                count += 1
    
    GPIO.output(27, GPIO.LOW) 
    GPIO.output(17, GPIO.LOW) 
    GPIO.cleanup()
except:
    GPIO.output(27, GPIO.LOW) 
    GPIO.output(17, GPIO.LOW) 
    GPIO.cleanup()
