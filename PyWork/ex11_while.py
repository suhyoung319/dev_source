# ex11_while.py
# while True: # 무한반복문
#     print("@@@@")

# 무한루프 돌다가 특정 조건일 때 중단시키기
while True:
    message = input('메시지 입력: ')
    if message =='exit':
        break
print('Bye Bye~~~')
# # break: 가장 가까운 반복문을 벗어남
# # continue: 특정 조건일 때 skip하고 해당 반복문을 계속 수행함
num=1
while num <6:
    num+=1
    if num==3:
        break
    print('num: ', num)

print('----------------')

num=1
while num <6:
    num+=1
    if num==3:
        continue
    print('num: ', num)

# [1] 1~ 무한대 범위의 정수 합을 구하세요
# 단 이 정수의 합이 2,000보다 크면 계산을 자동 중단하세요. 총합계를 출력
i=1
total=0
while True:
    total+=i
    if total >2000:
        break
    i+=1
print('total: ', total-i)
# [2] 1~100까지의 모든 정수의 합을 구하되 3의 배수와 7의 배수는 제외시키는 문장을 작성하세요
i=0
total=0
while i <100:
    i+=1
    if i%3==0 or i%7==0:
        continue
    print(i, end=',')
    total+=i
print('total: ',total)