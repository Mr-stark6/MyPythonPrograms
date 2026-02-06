def doFeedRpiTemp():
    global temp
    global mi
    global z
    now = datetime.now()
    date_tm = now.strftime("%Y-%m-%d %H:%M:%S")

    if(M!=mi):
     threading.Timer(60.0,doFeedRpiTemp).start()
     mqqt.postDataFeed({"dataPoint":date_tm, "paramType": "tm", "paramValue": temp})
     mi=M
     z=1
    else:
     if(z==2):
      #rerun program
      subprocess.run(["bash", "/home/pi/Desktop/Boot_time_program_initiating/init1.sh"])
      sleep(2)
      print("New baby born successfully")
      quit()
     else:
      threading.Timer(60.0,doFeedRpiTemp).start()
      z=z+1
     temp=0
     mqqt.postDataFeed({"dataPoint":date_tm, "paramType": "tm", "paramValue": temp})