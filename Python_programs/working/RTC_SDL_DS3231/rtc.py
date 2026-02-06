import time
import SDL_DS3231

ds3231 = SDL_DS3231.SDL_DS3231(2, 0x68)
ds3231.write_now()

while True:
 print("Hello")
 print("Raspberry Pi=\t" + time.strftime("%Y-%m-%d %H:%M:%S"))
 print("DS3231=\t\t%s" % ds3231.read_datetime())

 H = ds3231.hour()
 M = ds3231.minute()
 S = ds3231.second()
 print('%02d:%02d:%02d' % (H,M,S))
 
 
 if(H == 11 and M == 30 and S == 00):
  while True:
   print("Process Started...")
   H = ds3231.hour()
   M = ds3231.minute()
   S = ds3231.second()
   if(H == 11 and M == 30 and S == 20):
    print("Process Done.")
    break
 time.sleep(1)