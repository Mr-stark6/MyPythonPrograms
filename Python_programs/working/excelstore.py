from threading import *
from time import sleep
import os

i=0
while i<2:
 file = open("sensor_datas.csv", "a")
 if os.stat("sensor_datas.csv").st_size == 0:
  file.write("Time,Sensor1,Sensor2,Sensor3,Sensor4\n")
 now=1
 s1=2
 s2=3
 s3=4
 rawv=5
 file.write(str(now)+","+str(s1)+","+str(s2)+","+str(s3)+","+str(rawv)+","+"\n")
 file.flush()
 sleep(1)
 print("data stored")
 i+=1