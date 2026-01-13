# ex01.py
# 주석 단문 주석 (한 줄 주석)
# ctrl +/ (문장에 하면 주석)
# help(print)
print('hi','python')
print('hello','java','html','css', sep='@')
# \n : 개행 문자 escape 문자 (줄바꿈)
print('python\npython\npython')
print('java','java','java')
print('Script','Script','Script',sep='\n')
print('Hi'*3, end=' ') #end='\n' 이 기본값
print('Python~~')

with open('out.txt','w') as f:
    print("Hello World~~")
    # out.txt파일에 출력된다
# 내어쓰기: Shift + tab
print(5+8)
print(10-3)
print(20*3) # * : 곱셈
print(100/2)# / : 나누기

# 2+3=5
# print()함수 이용해서 수식을 출력해봅시다
print(2,'+',3,'=',5)
# format() 함수 이용해 출력해보자
print('{0} + {1} = {2}'.format(8,2, 8+2))

# 변수
a=9
b=4
# f-string 추천
print(f'{a} - {b} = {a-b}')
print(a,'-',b,'=',a-b)

lat='35.7N'
lng='120.07E'
# 위도: 35.1N 경도: 120.07E
# 위 문자열을 출력하세요
print(f'위도: {lat} 경도: {lng}')
print('위도:',lat, '경도:',lng)
price=35000
print(str(price) +'원') #변수 +문자열==> 문자열 결합이 일어남, str(): 정수값을 문자로 치환
# 35,000원
#형식 지정자
print(f'{price:,}원')
# {} 플레이스 홀더 내에 콜론(":")을 찍고 출력 크기와 형식을 지정
pi=3.141592 # 실수 %fx
r=10 #정수 %d
print('반지름: %d, PI: %f' %(r, pi))
# %d : 정수
# %f : 실수
# %s : 문자열
print('PI: %.2f' %pi) #3.14
# %전체자리수.소수점이하자리수f
print('%05.3f' %pi) #3.142
print('%07.2f' %pi) #0003.14

x="반갑습니다~"
z=55
y=789.14
# x, y, z 값들을 아래 형식으로 출력하세요
# x: 반갑습니다
print('x: %s' %x)
print('z: %d' %z)
print('y: %.1f' %y)