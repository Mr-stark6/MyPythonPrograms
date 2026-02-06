from time import sleep
from Adafruit_IO import Client
import Adafruit_ADS1x15

# Create an ADS1115 ADC (16-bit) instance.
# adc = Adafruit_ADS1x15.ADS1115()

# Or create an ADS1015 ADC (12-bit) instance.
adc = Adafruit_ADS1x15.ADS1115()

# Note you can change the I2C address from its default (0x48), and/or the I2C
# bus by passing in these optional parameters:
#adc = Adafruit_ADS1x15.ADS1015(address=0x49, bus=1)

# Choose a gain of 1 for reading voltages from 0 to 4.09V.
# Or pick a different gain to change the range of voltages that are read:
#  - 2/3 = +/-6.144V
#  -   1 = +/-4.096V
#  -   2 = +/-2.048V
#  -   4 = +/-1.024V
#  -   8 = +/-0.512V
#  -  16 = +/-0.256V
# See table 3 in the ADS1015/ADS1115 datasheet for more info on gain.
GAIN = 1
offsetVoltage = 2.5
sensitivity = 0.066
print('Reading ADS1x15 values, press Ctrl-C to quit...')
# Print nice channel column headers.
print('| {0:>6} | {1:>6} | {2:>6} | {3:>6} |'.format(*range(4)))
print('-' * 37)# Main loop.
while True:
    # Read all the ADC channel values in a list.
    values = [0]*4
    for i in range(4):
        # Read the specified ADC channel using the previously set gain value.
        values[i] = adc.read_adc(i, gain=GAIN)
        #print('i=', i)
        #print('\t\t')
        #print(values[i])
        # Note you can also pass in an optional data_rate parameter that controls
        # the ADC conversion time (in samples/second). Each chip has a different
        # set of allowed data rate values, see datasheet Table 9 config register
        # DR bit values.
        #values[i] = adc.read_adc(i, gain=GAIN, data_rate=128)
        # Each value will be a 12 or 16 bit signed integer value depending on the
        # ADC (ADS1015 = 12-bit, ADS1115 = 16-bit).
    # Print the ADC values.
    volt1 = (values[0] * 4.096) / 32767
    volt2 = (values[1] * 4.096) / 32767
    volt3 = (values[2] * 4.096) / 32767
    volt4 = (values[3] * 4.096) / 32767
    vin1 = volt1 
    vin2 = volt2 
    vin3 = volt3 
    vin4 = volt4 
    current1 = ((volt1 - offsetVoltage) / sensitivity);
    current2 = ((volt2 - offsetVoltage) / sensitivity);
    current3 = ((volt3 - offsetVoltage) / sensitivity);
    current4 = ((volt4 - offsetVoltage) / sensitivity);
    print('Raw ADC Values ...')
    print('\n')    
    print(values[0] , values[1], values[2], values[3])
    print('\n')    
    print(vin1,vin2,vin3,vin4)
    print('\n')    # Pause for half a second.
    sleep(0.5)
    print('Current of Compressors : ',current1,current2,current3,current4)


    print('\n')
    #print (volt)
    sleep(3)
