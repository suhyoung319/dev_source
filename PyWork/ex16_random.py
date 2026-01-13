# ex16_random.py
# 무한루프 돌면서 랜덤한 난수(실수)를 발생시키세요
# 단, 발생된 난수값이 0.01 미만이면 반복문을 종료 시킨 후
# 그동안 발생된 난수 개수를 출력하세요
# [2] names=['이순신','강감찬','이율곡','홍길동','권율']
# 위 사람들 중에서 랜덤하게 3명을 추출해 출력하세요
import random
cnt = 0
while True:
    r=random.random()
    print('r: ', r)
    cnt = cnt+1
    if(r <0.01):
        break
print(f'발생된 난수의 개수: {cnt}개')

print('---------------------------------')

name=["이순신","강감찬","이율곡","홍길동","권율"]
r= random.choices(name, k=3)
print('r: ', r)

print('---------------------------------')
# 랜덤하게 대문자 알파벳을 발생시키고자 한다면
# A: 아스키코드 65 B: 66
# Z: 아스키코드 90

num=90
ch= chr(num)    #문자로 변환하는 함수
print(ch)

print('---------------------------------')

# 알파벳 대문자를 랜덤하게 추출해서 아래와 같이 출력하세요
'''
Z O P R X
A F U P Q
E E C I Y
'''
# randint() + 중첩 for루프 (3행 5열)
for i in range(3):
    for j in range(5):
        r= chr(random.randint(65,90))
        print(r, end=' ')
    print()

print('---------------------------------')

'''
컴퓨터가 랜덤한 정수를 1~100사이 중 하나를 발생시킨다
이 숫자를 맞추는 게임을 작성하세요
무한루프 돌면서 사용자 입력을 받아 컴퓨터가 발생시킨 값과 같으면 "빙고"
를 출력하고 반복문을 빠져나오세요
만약 사용자가 입력한 값이 작으면 "더 큰수를 입력하세요"를 출력
크면 " 더 작은수를 입력하세요"를 출력하세요
게임 시도 횟수는 7번으로 제한합니다.
7번 이내에 맞추지 못하면 "실패!!" 출력후 종료하세요
'''
import random

computer_number = random.randint(1, 100)
attempts = 0  # 시도 횟수 카운트
max_attempts = 7

print("숫자 맞추기 게임 (1~100)")
print(f"기회는 총 {max_attempts}번입니다.")

while True:
    user_input = int(input(f"[{attempts + 1}회차] 숫자를 입력하세요: "))
    attempts += 1  # 입력할 때마다 횟수 증가

    if user_input == computer_number:
        print(f"빙고!! {attempts}번 만에 '빙고'!!")
        break
    elif user_input < computer_number:
        print("더 큰 수를 입력하세요.")
    else:
        print("더 작은 수를 입력하세요.")

    # 시도 횟수 제한 체크
    if attempts >= max_attempts:
        print(f"\n실패!! 정답은 {computer_number}였습니다.")
        break