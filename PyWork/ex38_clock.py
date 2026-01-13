# ex38_clock.py
'''
time모듈 이용하여
현재 시간 -년월일 시분초를 출력하는 myclock이란 함수를 구성하세요
이 함수를 호출하면 1초 단위로
"년월일 시:분:초"를 가져와 출력합니다
'''
import time
from time import time, sleep, localtime, strftime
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
myclock()
