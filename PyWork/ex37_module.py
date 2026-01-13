# ex37_module.py
# 내장 표준 모듈 리스트 확인
import sys
# print(sys.builtin_module_names)
print('#'*50)
import math
print(math.pi)  # 파이값
print(math.pow(2,6))    #2의 6승값
print(math.factorial(5))    # 5! =  5x4x3x2x1
# print(dir(math))
print('#'*50)

import datetime
print(datetime.datetime.now())  # 현재 날짜와 시간 출력
print(datetime.date.today())    # 현재 날짜 출력

tday=datetime.date.today()
yy=tday.year
mm=tday.month
dd=tday.day
print(yy,'년')
print(mm,'월')
print(dd,'일')
# 날짜와 시간 변경
# datetime의 replace() 메소드 사용
s_time = datetime.datetime.now()
print(f's_time: {s_time}')

s_time = s_time.replace(month=4, day=5)
print('날짜 변경후----------')
print(f's_time: {s_time}')

# datetime.datetime.now()
# datetime 모듈에 별칭을 주어 참조해보자
# import 모듈명 as 별칭
import datetime as dt
s_time = dt.datetime.now()
print(s_time)
# 요일 정보
print(s_time.weekday()) # 2
# 0:월 ,1:화 ,2:수 ,3:목 ,4:금 ,5:토 ,6:일
days= ['월','화','수','목','금','토','일']
print(days[s_time.weekday()],'요일')

# 2026년 8월 15일이 무슨 요일인지 알아내서 출력하세요
theDay=dt.datetime.now()
theDay=theDay.replace(month=8, day=15)
print(f'광복절: {theDay}')
print(days[theDay.weekday()],'요일')

d_day=dt.datetime(2026,11,17,hour=8, minute=10)
print(d_day)
today=dt.datetime.now()
print(today)

time_gap = d_day - today
# 수능일까지 남은 시간
print('time_gap: ',time_gap,type(time_gap))
print(time_gap.days,'일 남았습니다')

# [1] 오늘 날짜와 함께 올해 크리스마스까지 남은 날짜와 시간을 구해 출력해보세요
# 올해 크리스마스까지 xx일 xx시간 남았습니다
xmas=dt.datetime(2026,12,25)
tday=dt.datetime.now()
gap = xmas - tday
print(f'오늘 날짜: {tday.year}/{tday.month}/{tday.day}/{days[tday.weekday()]}')
print(f'크리스마스 날짜: {xmas.year}/{xmas.month}/{xmas.day}/{days[xmas.weekday()]}')
hour=60*60  # 3600
print('크리스마스까지 {}일 {}시간 남았습니다'.format(gap.days, int(gap.seconds/hour)))

# [2] 다가오는 자신의 생일까지 남은 날짜와 시간을 출력해보세요

# 100일 뒤 날짜 구하기
# datetime모듈의 timedelta 라는 클래스를 이용하면
# + - 연산자 이용하여 시간의 차이 연산 가능

# 100일 뒤 경과 시간 구하기

day100 = dt.timedelta(days=100)
print(day100)
after100 = dt.datetime.now() + day100
print(f'100일 뒤: {after100}')
before100 = dt.datetime.now() - day100
print(f'100일 전: {before100}')

# 현재 시간 3시간 뒤를 출력하세요
# 현재 시간 2시간 전을 출력하세요
hour3 = dt.timedelta(hours=3)
hour2 = dt.timedelta(hours=2)
print(hour3)
after3 = dt.datetime.now() + hour3
before2= dt.datetime.now() - hour2
print(f'3시간 뒤: {after3} 2시간 전: {before2}')

# time 모듈
'''
- 시간 관련 정보를 제공하는 모듈
- 1970년 1월1일 0:0:0 UTC를 기준으로 지금까지 경과한 시간을
백만분의 1초 단위로 기록하고 저장하는 체계를 갖는다
이 시작 시간을 epoch라고 함
'''
import time
seconds=time.time()
print(seconds)  #70/1/1 이후 경과한 시간을 초단위로 표시
# 1년을 초단위로 계산해보자
unit = 60*60*24*30.44*12
print(unit)
ctime = seconds//unit
print(ctime)
print('ctime: ',ctime)
print(int(1970+ctime))

# time모듈의 localtime() 사용ㅇ하면 연산을 다 해준다
local_time = time.localtime(seconds)
# time 모듈의 strftime()을 이용해서 날짜와 시간 서식포맷을 이용해 출력
print(time.strftime('%Y-%m-%d %H:%M:%S',local_time))

# time모듈을 이용하면 시계를 만들 수 있다
# time.sleep(초) : 지정된 초 시간동안 block된다
"""while True:
    print('오늘도 즐거운 하루되세요~~')
    time.sleep(2)   # 2초동안 블럭
"""

import datetime as dt
print(dt.datetime.now())

# from 모듈명 import 함수명|변수|클래스명
from datetime import datetime
print(datetime.now())