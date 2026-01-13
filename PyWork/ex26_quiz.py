# ex26_quiz.py
# [문제1]
works = ['Cleaning', 'Shopping', 'Study', 'Walking', 'Testing']
print(f"오늘할 일 {works}")
while works:
    done_work = works.pop(0)
    print(f"마무리한 일: {done_work}")
    
    if works:
        print(f"남은 일:  {works}")
    else:
        print("할일 끝~~~")
print('*'*30)
# [문제2]
title=['국어','영어','수학','물리','화학','한국사']
score=[55,35,40,70,65,30]

print(f'{title[0]}: {score[0]}점')
print(f'{title[1]}: {score[1]}점')
print(f'{title[2]}: {score[2]}점')
print(f'{title[3]}: {score[3]}점')
print(f'{title[4]}: {score[4]}점')
print(f'{title[5]}: {score[5]}점')
print('----Test 결과-----------------------')
total_score = sum(score)
avg_score = sum(score)/len(score)
print(f'합계 점수: {total_score}점')
print(f'평균 점수: {avg_score:.1f}점')
failing_subjects = []
for i in range(len(score)):
    if score[i] < 40:
        failing_subjects.append(title[i])
        print(f'합계 점수: {total_score}점')
print(f'평균 점수: {avg_score:.1f}점')
print(f'40점 미만 과목수: {len(failing_subjects)} 과목명: {failing_subjects}')

# 5. 합격/불합격 판정 로직
# 조건: 평균 60점 이상 AND 과락 과목 0개
if avg_score >= 60 and len(failing_subjects) == 0:
    print("축하합니다! 합격입니다. :)")
else:
    print("안타깝지만...불합격입니다. ㅜㅜ")

print('-' * 34)

# tip) enumerate() 함수 활용
'''
enumerate(iterable, start=0)
- iterable : 리스트/튜플/문자열 등 반복 가능한 객체
- start : 인덱스를 시작할 번호(기본값:0)
enumerate()는 "index + 값"을 한번에 받고자 할 때 사용
'''
nums=[10,20,30]
# for in 루프 이용 => 값만 출력
for n in nums:
    print(n)

for idx, value in enumerate(nums):
    print(f'{idx} : {value}')
'''
0 : 10
1 : 20
2 : 30
'''