# ex12_for.py
# for 루프문
# for 변수 in range(시작값, 종료값, 증가/감소치)
#   실행문

for i in range(5):
    print('Welcome to everyoun!!', i)

for i in range(1, 10, 2): #(초기값, 종료값, 증가/감소값)
    print('Be Happy~', i)

# [1] 1~50까지의 정수 중 7의 배수만 출력 for루프 이용
for i in range(1,51):
    if i % 7==0:
        print(i, end=',')
print()
print('----------------------')
# [2] 0~9까지의 정수를 거꾸로 출력해보세요
for i in range(9,-1 ,-1):
    print(i, end=',')
print()
print('----------------------')
# [3] 1~10까지의 합을 구하되 덧셈식도 같이 출력하세요
# 1+2+3+4+...+10 = 55
total=0
for i in range(1,11):
    if i < 10:
        print(i,end='+')
    else:
        print(i,end='=')
    total+=i
print(total)