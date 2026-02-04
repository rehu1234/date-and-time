#datetime,math,random,as
import datetime
import time
while True:
    now=datetime.datetime.now()
    current_time=now.strftime("%H:%M:%S")
    #print(current_time)
    print(f"\r(current_time)",end="",flush=True)
    '''
    \r-carriage return
    point end=""
    flush=True
    '''
    time.sleep(1)