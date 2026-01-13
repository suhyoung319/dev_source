# ex24.list.py

'''
# 자료구조 : list, tuple, dict, set
list : 순서를 기억, 인덱스로 관리, 데이터 변경 가능(mutable)
tuple : 데이터 변경 불가능(immutable)
dict : 인덱스로 관리 하는 것이 아니라 key값과 value값을 매핑하여 관리
        key값이 중복되어선 안된다.
set : 데이터 중복을 허용하지 않음
[1] list 
- 인덱스로 관리
- 순서 있음
- 데이터 중복 허용
- 저장되는 요소들이 타입이 같을 필요는 없음
'''
list1 = [] # 빈 리스트
list2 = [1,2,3,4,5] # 정수 리스트
list3 = ['Hello', "Hi", '안녕'] # 문자 리스트 
list4 = [1,'Bye', 3.14,True] # 혼합 리스트
# 리스트 크기 확인 : len()함수
print(list1, len(list1))
print(list2, len(list2))
print(list3, len(list3))
print(list4, len(list4))

print(type(list4)) # list Type

print('list4[0]', list4[0])
print("list4[3]=", list4[3])
# print("list4[4]=", list4[4]) # Error

print("-----"*6)
# for 변수 in 리스트 : 
    # 실행문
# 리스트에 저장된 요소들이 순차적으로 변수에 할당
# list4에 저장된 요소들을 반복문 이용해 모두 출력해보세요

for i in list4 :
    print(i, end= ", ")
print()

lst1 = []
lst2 = list() # list()함수 이용 빈 리스트 생성
lst3 = list((10,20,30)) # 튜플을 리스트로 생성

print(lst1)
print(lst2)
print(lst3)

# range 함수 이용해서 리스트 생성
lst4 =list(range(11,21))
print(lst4)


# 문자열=> 리스트
lst5 = list('Hello Python') 
print(lst5)

#  1부터 30까지 정수 중 홀수 요소를 갖는 ood_list라는 리스트를 생성하세요
# for 루프를 이용해 odd_list에 저장된 값을 모두 출력하세요
''' 방법 [1]
for i in range (1,31) :
    if i % 3 == 0 :
        print(i, end = " ")
    
odd_list = i 
'''

#방법 [2]
odd_list2 = []
total = 0
for i in range(1,31) :
    if i%2 == 1 :
        odd_list2.append(i) # odd_list에 추가
print(odd_list2)

for value in odd_list2:
    print(value, end=" ")
    total += value #누적합계
print()
print(f"1~30까지의 홀수들의 합계 : {total}")
print(sum(odd_list2))

'''방법 [3]
odd_list = [ i for i in  range(i,31,2)] #comprehension
print(odd_list)
'''
# 'Korea','Japan', 'India', 'France' 를 저장하는 nations라는 리스트
# 생성. 리스트의 크기 출력하고 for루프 이용해 모두 출력
nations = ['Korea','Japan','India','France']
for a in nations :
    print(a,len(nations))


# nations리스트에 저장된 첫번째 요소값만 출력
print(nations[0]) # 양수 인덱스


#nations리스트에 저장된 마지막 요소값만 출력
print(nations[3])
print(nations[len(nations)-1]) # -1 +1len(nations) : 마지막 요소의 인덱스

# 음수 인덱스 : -1,-2
print(nations[-1])
print(nations[-2])
print(nations[-3])
print(nations[-4])

lst6 = [10,20,30,'Hello',"Python",False]
print('*'*20)
print(lst6)
# 리스트 slicing : 특정 범위 내 요소들을 추출할 때 슬라이스를 허용
# 리스트명[start : end : step] 인덱스 start부터 end-1까지 추출
print(lst6[2:5])
print(lst6[3:6])
print(lst6[3:]) # 3에서 시작해서 끝까지 슬라이싱
print(lst6[0:3])
print(lst6[:3])
print(lst6[:])
lstCopy= lst6[:]
print(f'lstCopy: {lstCopy}')
print(f'lst6: {lst6}')
# lstCopy의 뒤에서 3번째 요소의 값을 "안녕"으로 수정해보세요.
lstCopy[-3]="안녕"
print(f'lstCopy: {lstCopy}')
print(f'lst6: {lst6}')


jumin = '030412-1234567'
# 문자열은 기본적으로 리스트임
# [1] jumin에서 생년월일을 추출하여 출력하기 030412 / 03년 4월 12일생
birth=jumin[0:6]
birth2=jumin[:6]
print(f'birth={birth}, birth2={birth2}')
print('%s년 %s월 %s일생' %(jumin[:2], jumin[3], jumin[4:6]))
print(jumin[0:6])
# [2] 주민번호 뒷자리 추출하여 출력하세요
print(f'주민번호 뒷자리={jumin[-7:]}')
print(jumin[7:])
# [3] 주민번호에서 짝수 위치 문자열 출력하세요
# 리스트[start:end:step]
print(jumin[0::2])
print(jumin[::2])
# [4] 주민번호에서 홀수 위치 문자열 출력하세요
print(jumin[1::2])
# [5] 주민번호를 역순으로 출력하세요
print(jumin[::-1])
# jumin의 인덱스는 0 ~ 13
# print('jumin[20]', jumin[20]) # 이건 에러
# slicing 사용시 인덱스 초과해도 오류가 나지 않음
print('jumin[:20]: ', jumin[:20])

# 음수 인덱스로 슬라이싱
nums=[10,20,30,40,50]
# 30,40을 추출하되 음수 인데기스 이용하세요
print(nums[-3:-1])
print(nums[-3:])