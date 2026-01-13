# ex29_quiz.py
'''
[1] member리스트를 이름 가나다 순으로 정렬해 출력하세요
[2] member 회원 중 '신석하' 회원을 탈퇴 시키세요
[3] 신입 회원 '도지원'을 추가하세요
[4] 정우람 회원을 정가람으로 변경하세요
[5] 이름 내림차순으로 정렬해 다시 출력하세요
'''
member=['정우람','박으뜸','배힘찬','천영웅','신석하','강민규','전민수','박찬호','이승엽']
print(member)
member.sort()
print(member)
member.remove('신석하')
print(member)
member.append('도지원')
print(member)
idx = member.index('정우람')
member[idx] = '정가람'
print(member)
member.sort(reverse=True)
print(member)
print('-'*30)
# 문제2
# 1 ~ 45 사이의 임의의 정수 6개를 비복원 추출하여 리스트와 튜플에 저장하는 프로그램을 작성하시오.
# 비복원 추출: 중복되는 값 없이 추출. random.sample()=> 비복원 추출함. 이거 사용하지 말고 해보기
# random.randint(a,b) => a:시작값 b:끝값
import random
randomnum= []
while len(randomnum)<6:
    num = random.randint(1,45)
    if num not in randomnum:
        randomnum.append(num)
print(randomnum)