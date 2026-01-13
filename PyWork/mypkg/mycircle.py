# mycircle.py
from math import pi

# 원의 면적을 반환하는 함수
def getCircleArea(radius):
    return pi*radius**2
# 원의 둘레를 반환하는 함수
def getCircleDiameter(radius):
    return 2*pi*radius
# 출력하는 함수
def circle_format(value, msg="결과: "):
    print('{0} : {1}'.format(msg, value))