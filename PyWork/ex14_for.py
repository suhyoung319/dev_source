# ex14_for.py
'''
중첩 반복문
반복문:
    반복문:
        실행문1
    실행문2
2개이상의 바녹문을 중첩해서 사용하는 경우
이 경우 바깥쪽 반복문은 행을
안쪽 반복문은 열을 반복하는데 사용한다
'''
for i in range(1,4): # 3행
    for j in range(1,3): # 2열
        print(f'({i}, {j})', end=' ')
    print()
print('--------------------')
# [1] *을 3행5열로 출력하기
for i in range(3): # 3행
    for j in range(5): #5열
        print("*", end="")    
    print() # 줄바꿈
print('--------------------')
# [2]
for i in range(4):
    mt =''
    for j in range(i):
        mt = mt + '*'
    print(mt + '*')
print('--------------------')

# [3] 중첩 for루프 이용해서 구구단 전체 출력하기
for i in range(1,10) :
    for j in range(2,10) :
        total = i*j
        print(f"{i}X{j}={total}", end=" ")
    print()
print('--------------------')