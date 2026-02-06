#Checking Internet connection
def is_connected(hostname):
  try:
    # see if we can resolve the host name -- tells us if there is
    # a DNS listening
    host = socket.gethostbyname(hostname)
    # connect to the host -- tells us if the host is actually
    # reachable
    s = socket.create_connection((host, 80), 2)
    s.close()
    #print(host)
    return True
  except:
     pass
  return False


while True:
 Net = is_connected(REMOTE_SERVER)
 if(not Net):
  I=0
 if(Net and I == 0):
  mqqt = c.iotMQQT()
  I=1
  