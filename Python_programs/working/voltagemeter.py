import board
import time
import busio
from adafruit_extended_bus import ExtendedI2C as I2C
#only on MU Compiler, NOT in terminal

i2c = busio.I2C(board.SCL, board.SDA)

import adafruit_ads1x15.ads1115 as ADS
from adafruit_ads1x15.analog_in import AnalogIn

ads = ADS.ADS1115(i2c)
chan = AnalogIn(ads, ADS.P0)
chan1 = AnalogIn(ads, ADS.P1)
chan2 = AnalogIn(ads, ADS.P2)
chan3 = AnalogIn(ads, ADS.P3)
ads.gain = 2/3
volt = chan.voltage/0.2
while True:
 print(chan.value, chan1.value, chan2.value, chan3.value)
 time.sleep(2)