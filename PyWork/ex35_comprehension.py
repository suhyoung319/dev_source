# ex35_comprehension.py
# 컴프리헨션 - 반복문 축약
# 파이썬에서는 4가지 종류의 축약을 지원한다
# list/ set/ dict/ generator

# list에 적용하는 축약
#(1) 변수= [실행문 for 변수 in 열거형객체]
#(2) 변수= [실행문 for 변수 in 열거형객체 if 조건식]
#(3) 변수= [실행문1 if 조건 else 시랭문2
#                for 변수 in 열거형 객체]

nums = [i for i in range(1,11)] #컴프리헨션
print(nums)

nums2 = list(range(1,11))
print(nums2)

#(1) 1~10사이의 값의 5배 값을 갖는 리스트를 lst1에 할당후 출력
lst1=[i*5 for i in range(1,11)]
print(lst1)
#(2) 0~20사이 짝수 리스트로 생성하는 축약문 작성후 출력
lst2=[i for i in range(0,21) if i%2==0]
print(lst2)
#(3) 1~10사이의 값의 제곱 값을 리스트로 생성하는 축약문 작성후 출력
lst3=[i**2 for i in range(1,11)]
print(lst3)
#(4) 1~20까지 수 중 짝수가 위치한 곳에는 'even'을 홀수가 위치한 곳에는 'odd'를
# 담는 lst5 생성후 출력 if~else사용
lst5=["even" if i%2==0 else "odd" for i in range(1,21)]
print(lst5)

# 딕셔너리 축약문 ==> {} 사용
# 변수= {표현식 for key,value in zip(열거형객체1, 열거형객체2)}
names=['김영철','최미나','서희영']
grades=['A','B','C']
# 축약문 이용해서 names와 grades를 키와 값으로 매핑한 딕셔너리로 만드세요
# 변수명: dct
dct={k:v for k,v in zip(names,grades)}
print(dct)
print(zip(names,grades))

students=['철수','영희','길동','민형']
scores=[50,80,99,60]
# 60점 이상이면 합격 그렇지 않으면 불합격
# 철수: 불합격
# 영희: 합격 ... => dict에 담아 출력하세요
# 축약식을 사용하세요
dct2 = { k: '합격' if v>=60 else '불합격' for k,v in zip(students, scores)}
print(dct2)

jumsu =(('김성한',88,85,99),)
# jumsu 에서 이름과 국어 점수만 추출하세요
name,kor,eng,math=zip(*jumsu)   # *jumsu: tuple unpacking
print(name[0],kor[0])   #**dict: dict unpacking

# dict 축약문: {key:value for 변수 in 열거형객체}
# set 축양문: {value for 변수 in 열거형 객체}
nums=[1,2,2,3,4,5,1,1]
# nums에서 중복되지 않는 값들만 추출하여 set객체로 출력하세요. 축약문 사용
st={ x for x in nums}
print(st)

st2=set(nums)
print(st2)

st={x**3 for x in nums}
print(st)

# 중첩 for문 축약문
# [표현식 for a in A for b in B]
A=[1,2,3]
B=[4,5,6]
# A * B 의 결과값을 result변수에 담되 list형태로
# 축약문 사용해서
# result=[4,10,18]
result={a*b for a in A for b in B}
print(result)