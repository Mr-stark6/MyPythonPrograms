from threading import *
from time import sleep


x=0

y=1
class a(Thread):
 def run(self):   #IMPORTANT NOTE: function name must be run();
  global x
  while True :
   print('a')
   x+=1
   print(y)
   sleep(0.5)
 
  
class b(Thread):
 def run(self):   #IMPORTANT NOTE: function name must be run();
  while True :
   try:
    print('b')
    print(x)
    sleep(0.5)
   except Exception:
    print("error b") 
  
class c(Thread):
 def run(self):   #IMPORTANT NOTE: function name must be run();
  while True :
   try:
    print('c')
    sleep(0.5)
   except Exception:
    print("error c") 


ta=a()
tb=b()
tc=c()
ta.start()
sleep(0.2)
tb.start()
sleep(0.2)
tc.start()
sleep(0.2)


