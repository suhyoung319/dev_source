# ex10_while.py
# 반복문(loop 문)
# -for루프
# -while루프
'''
변수 선언 및 초기화
while 조건식:
    실행문장
    증가 또는 감소식
조건식이 True이면 while루프 안의 블럭을 수행하고
        False이면 반복문을 벗어난다
'''
# Python을 5번 출력
i=0
while i< 5:
    print("Python", i)
    i+=1  # i=i+1 이렇게 써도됨
j=10
while j>0:
    print('Bye', j)
    j-=2

# [1] while문 이용해서 아래 값을 출력하기
# 1 3 5 7 9
i=1
while i<10:
    print(i)
    i+=2
# [2]
# 4 3 2 1 0
i=5
while i>=0:
    print(i)
    i-=1
# [3] while문 이용해서 1부터 10까지의 합을 구하고 출력하기
i=1
total=0
while i<=10:
    total+= i
    i+=1
print(total)

#문제
# 0부터 99까지 출력해 보세요.
i=0
while i<100:
    print(i)
    i+=1
# 0부터 99까지 거꾸로 출력해보세요.
i=99
while i>=0:
    print(i)
    i-=1
# 0부터 99까지 합계를 구하세요.
i=1
total=0
while i<=99:
    total+=i
    i+=1
print(total)

# [5] 1~50까지의 모든 정수 중 3의 배수만 출력하세요
i=3
while i<=50:
    print(i)
    i+=3
# [6] 1~30까지의 정수를 출력하되 아래와 같이 출력하세요
# 1 2 3 4 땅콩 6 7 8 9 찐콩 11 12 13 14 땅콩 16 17 18 19찐콩 ...
z=1
while z<31:
    if z % 10 == 0:
        print("찐콩",end=' ')
    elif z % 5 == 0:
        print('땅콩',end=' ')
    else:
        print(z, end=' ')
    z+=1

# [7] 구구단 중 특정 단을 input('몇 단? :')함수로 입력받아 구구단 식과 결과값을 출력하세요
dan = int(input('단수를 입력하세요: ')) 
i=1
while i<10:
    print(f'{dan} x {i} = {dan*i}')
    i+=1