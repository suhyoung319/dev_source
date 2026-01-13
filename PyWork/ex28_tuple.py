# ex28_tuple.py
'''
tuple
- 순차적 데이터를 관리하는 자료형 => 리스트와 동일하지만, 변경 불가능한 특성을 갖는다 (immutable)
- 생성은 가능 / 수정,삭제,추가는 불가능
- 리스트에 비해 처리 속도가 빠르다
'''
t1=()   # [] => 리스트 , () => 튜플
t2=(1,2,3,4)    # 정수 튜플
t3=('A','B','C','D')    # 문자 튜플
t4=(120,'Banana',85.1, True)    # 혼합 튜플

print(t1, type(t1))
print(t2, type(t2))
print(t3, type(t3))
print(t4, type(t4))
# 100요소를 갖는 t5 튜플 생성
t5=(100)    # 이건 튜플이 아니라 정수값 int
print(t5, type(t5))
t6=(100,)   # 숫자 뒤에 , 붙여야 튜플 tuple
print(t6, type(t6))
# 튜플 조회
print(t4[0], t4[2])
# 튜플 수정
# t4[0]='Hello' # 이렇게 수정 불가능 에러뜸
# 추가 수정 삭제 불가능
t7=10,20,30
print(t7, type(t7))
# packing: 하나의 변수에 여러 값을 할당
# unpacking: 패킹된 변수에서 여러 값을 꺼내는 것
x,y,z=t7    # 언패킹
print(x)
print(y,z)

# 리스트 언패킹
lst=['a','b','c','d']
x,y, *others = lst
print(x) # a
print(y) # b
print(others) # ['c','d']

'''
(1919,3,1) 튜플을 생성
그런뒤 unpacking을 통해 year,month,day변수에 할당후 아래와 같이 출력하시오
1919년 3월1일은 삼일절 입니다.
'''
lst=[1919,3,1]
year,month,day = lst
print(f'{year}년 {month}월 {day}일은 삼일절 입니다')

# list 2개를 만들고 하나로 합치기
lst1=[1,2,3]
lst2=[10,20]
print(lst1)
print(lst2)
print(lst1+lst2)

lst1.extend(lst2)
print('lst1: ', lst1)

# 튜플 합치기: + 만 ㅈ원된다.
t1=100,200
t2='a','b','c'
t3=t1+t2
print(t3)
# t1.extend(t2) : 이건 안됨
# 튜플
# (1) + : tuple요소들을 연결해서 하나로 합침
# (2) * : tuple의 반복 연산 수행
t4=t1*3
print(t4)
# 튜플: 불변성. 조회용
# 튜플 요소를 변경해야 한다면?
# => list로 변환한 후 => list요소값을 변경한 후 => 다시 tuple로 변환한다
# tuple => list로 변환: list(대상튜플)
# list => tuple로 변환: tuple(대상리스트)
print(t2)   # ('a', 'b', 'c') => 'c'를 대문자 'C'로 변경하세요
# t2[-1]='C'    # TypeError: 'tuple' object does not support item assignment
l2=list(t2)
print(l2, type(l2)) # ['a', 'b', 'c'] <class 'list'>
l2[-1]='C'
print(l2)   # ['a', 'b', 'C'] 변경완료
t3=tuple(l2)
print(t3, type(t3))   # ('a', 'b', 'C') <class 'tuple'>

# 튜플의 메소드
# (1) count(x): 튜플 내에 x가 몇개 있는지 반환
# (2) index(x): 튜플 내에 x가 몇번째 인덱스 위치에 있는지 반환
t=(10,20,30,90,80,20,40,20,10)
cnt1= t.count(10)
cnt2= t.count(20)
print(cnt1)
print(cnt2)
print(f'10의 개수: {cnt1}, 20의 개수: {cnt2}')
idx=t.index(80)
print(f'80이 저장된 위치(index): {idx}')

# sorted()함수이용해서 t를 오름차순 정렬
# 내림차순 정렬도 해보기
print(t)    # (10, 20, 30, 90, 80, 20, 40, 20, 10)
asc_t=tuple(sorted(t))  # (10, 10, 20, 20, 20, 30, 40, 80, 90)
print(asc_t)

desc_t=sorted(t, reverse=True)  # [90, 80, 40, 30, 20, 20, 20, 10, 10]
print(desc_t)

# 함수에서 여러 값을 반환하는 경우 => tuple
import math
def area_circle(radius):
    result= math.pi*radius**2   # 원의 면적
    result2=2*math.pi*radius    # 원의 둘레
    return result, result2

# 반지름이 30인 원의 면적,둘레를 출력하세요
u= area_circle(30)
print(u, type(u))
a,b= area_circle(10)    # unpacking
print(f'반지름 10인 원의 면적: {a:.2f}, 원의 둘레: {b:.2f}')

# [문제1]
test=(['3+9=?', 12, 3],['24/4=?',6,2],['99-35=?',64,5],['1-(10+4)=?',-13,10],['2의 5승은?',32,20])
'''
반복문 돌면서 test에 저장된 문제를 풀어봅시다
사용자가 정답을 입력합니다 input()함수 활용
사용자가 입력한 값이 정답과 일치하는지 체크해서 일치하면 해당 점수 배점하세요
[출력 예시]
정답 개수: 3개
오답 개수: 2개
Total Score: 23점
'''
correct_count = 0
wrong_count = 0
total_score = 0

for i, t in enumerate(test, start=1):
    user_input = input(f"[{i}번 문제] {t[0]} ")
    
    if int(user_input) == t[1]:
        print(f"정답입니다! (+{t[2]}점)")
        correct_count += 1
        total_score += t[2]
    else:
        print(f"오답입니다. 정답은 {t[1]}입니다.")
        wrong_count += 1
    print("-" * 30)

print(f"정답 개수: {correct_count}개")
print(f"오답 개수: {wrong_count}개")
print(f"Total Score: {total_score}점")