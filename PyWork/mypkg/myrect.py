# myrect.py
# 사각형 면적을 구해 반환하는 함수
# getRactArea(w,h)

# 출력하는 함수
# rect_format(value,msg='결과: ')
import math

def getRactArea(w,h):
    return w*h

def rect_format(value, msg='결과: '):
    print('{0} : {1}'.format(msg, value))