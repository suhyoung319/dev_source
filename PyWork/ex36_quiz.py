# ex36_quiz.py
# [문제1]
'''
(학생명, 국어,수학, 영어) 형태의 tuple 데이터 여러 개가
튜플에 저장되어 있다
이러한 튜플을 zip()함수 사용하여
수학 성적만 추출한 뒤 수학 성적의 평균을 구하는 코드를 
작성하세요
'''
scores=(
('김성한',88,95,90),
('이영희',85,100,76),
('최동길',70,80,90),
('황순원',100,88,77)
)
name,kor,math,eng=zip(*scores)
avg=sum(math)/4
print(avg)

# [문제2] 구구단 중 2,3 단의 결과값을 담고 있는
# 리스트를 만들어서 출력하세요 (축약문 사용)
# [2,4,6,...3,6,9,...]
gugudan={a*b for a in range(2,4) for b in range(1,10)}
print(gugudan)

# [문제3]다음 리스트에서 문자열의 길이가 3 이상인 단어만 
# 대문자로 변환하여 새로운 리스트를 생성하시오. (축약문)
# hint) 문자열 upper():대문자로 변환/lower() : 소문자로 변환
words = ["hi", "python", "sun", "go", "coffee", "cat"]
result={a.upper() for a in words if len(a)>=3}
print(result)

# [문제4]아래 리스트에서 문자열이면서 알파벳으로만 구성된 요소만 
# 모두 소문자로 변환하여 새로운 리스트를 생성하시오. (리스트 컴프리헨션 활용)
data = ["Hello", "WORLD", 123, "Python3", "AI", "deep"]
result = [a.lower() for a in data if isinstance(a, str) and a.isalpha()]
# isinstance(a,str) : a가 문자열(str)타입이냐?
# isalpha() : 문자열인것들중 알파벳인지 확인
print(result)