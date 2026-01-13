#ex33_set.py
'''
set => 집합
- 무순서
- 데이터 중복을 허용하지 않음
- 변경 가능(mutable)
'''
set1={}
set2=set()
set3={1,2,3}
set4={'H','e','l','l','o'}

print('set1: ', set1, type(set1))
print('set2: ', set2, type(set2))
print('set3: ', set3, type(set3))
print('set4: ', set4, type(set4))

print(len(set4))

# set4를 for루프 이용해서 출력
for val in set4:
    print(val, end='')
print()

# 데이터 추가: 변수명.add(값)
# 데이터 수정: 변수명.update(수정할값)
# 삭제: 변수명.remove(값)  변수명.discare()
# remove()는 삭제할 값이 없으면 kyeError
# discard()는 해당 값이 없더라도 유라 나지 않음
# [실습] 빈 셋을 생성 => set5
# (1) 데이터 추가하기: 99,88
# (2) 데이터를 추가하되 [10,100,1000] 값으로 수정하기
# (3) 데이터 삭제 1000삭제
# (4) set5 출력
set5= set()
set5.add(99)
set5.add(88)
print(set5)

set5.update([10,100,1000])
print(set5)

# set5.remove(2000) # KeyError: 2000 오류발생
set5.discard(2000)  # discard()는 오류 없음
set5.remove(1000)
print(set5)

# 순서를 유지해서 집합에 저장하려면?
lst=list(set5)
print(lst)
lst.sort()  #오름차순
print(lst)

set6=set(lst)
print(set6) # 무순서

# 집합 연산
s1={1,2,3}
s2=set((5,2,7,1,5))
print('s1= ', s1)
print('s2= ', s2)
# (1) 합집합: |   또는   union()
# (2) 교집합: &   또는   intersection()
# (3) 차집합: -   또는   difference()
# (4) 여집합: ^   또는   symmetric_difference()
print(s1|s2)
print(s1.union(s2))

print(s1&s2)
print(s1.intersection(s2))

print(s1-s2)
print(s1.difference(s2))

print(s1^s2)
print(s1.symmetric_difference(s2))
