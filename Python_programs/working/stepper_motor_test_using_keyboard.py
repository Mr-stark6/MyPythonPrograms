# install library using this cmd "pip3 install pynput"
from pynput import keyboard
import RPi.GPIO as GPIO # Import Raspberry Pi GPIO library
from time import sleep # Import the sleep function from the time module
from threading import *

GPIO.setwarnings(False) # Ignore warning for now
GPIO.setmode(GPIO.BCM) # Use physical pin numbering

pul_pin = 17
dir_pin = 27

GPIO.setup(pul_pin, GPIO.OUT, initial=GPIO.LOW)
GPIO.setup(dir_pin, GPIO.OUT, initial=GPIO.HIGH) 

delay=0.0001

global s
s=0

def on_press(key):
    global s
    try:
        if(key.char == 'w'):
          print("forward running")
          GPIO.output(dir_pin, GPIO.HIGH)
          s=1
        if(key.char == 's'):
          print("Backward running")
          GPIO.output(dir_pin, GPIO.LOW)
          s=1
        if(key.char == 'a'):
          print("Stopped")
          s=0         
    except AttributeError:
        print('special key pressed: {0}'.format(
            key))

def on_release(key):
    if key == keyboard.Key.esc:
        # Stop listener
        return False

class a(Thread):
 def run(self):
  global s
  while(1):
     if(s==1):
      GPIO.output(17, GPIO.HIGH)
      sleep(delay)
      GPIO.output(17, GPIO.LOW)
      sleep(delay)

ta=a()
ta.start()
# Collect events until released
with keyboard.Listener(
        on_press=on_press,
        on_release=on_release) as listener:
    listener.join()



