# myclock.py
import datetime as dt
from time import*
# from time import * : *를 쓰면 time모듈에 있는 모든걸 다 사용한다라는 뜻

def myclock():
    # seconds=time.time() ==> import time 할 경우
    while True:
        seconds = time() # ==> from time import time 할 경우
        # print(seconds)
        ltime = localtime(seconds)
        strtime = strftime('%Y-%m-%d %H:%M:%S')
        print(strtime)
        sleep(1)

def getToday():
    tday=dt.date.today()
    return tday