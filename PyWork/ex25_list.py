# ex25_list.py
# list의 주요 함수(메서드)
# [1] 추가 : append()
# [2] 삭제 :
'''
pop() : 맨 뒤의 요소부터 제거
pop(위치) : 특정 인덱스 위치의 요소를 제거
remove(값) : 특정 값을 제거. 해당 값이 여러 개 있다면 인덱스가 가장 낮은 요소 1개만 삭제
del 리스트명[인덱스] : 특정 위치의 요소를 제거
clear() : 리스트의 모든 요소를 제거
'''
lst=[1,2,3,'good~','nice!!', False, True]
print(lst, len(lst))
# 'Excellent'를 추가 후 lst를 출력
lst.append('Excellent')
print(lst)

# 맨뒤의 Excellent를 삭제하세요
lst.pop()
print(lst)
# 맨앞의 1을 삭제하세요
lst.pop(0)
print(lst)
# False값을 제거하세요
lst.pop(-2)
print(lst)
# 값으로 제거
lst.remove('good~')
print(lst)

del lst[2]
print(lst)

# lst에 저장된 요소 모두 지우세요
lst.clear()
print(lst)

# 수정 처리
for i in range(1,5):
    lst.append("Hi"+str(i))
print(lst)
# 'Hi 3'을 'Hello 3'으로 수정하세요
lst[2]='Hello 3'
print(lst)
# 'Hello 3'이란 문자열이 위치한 곳의 인덱스 번호를 반환함. 찾는 값이 없으면 오류
idx=lst.index('Hello 3')
print('idx: ',idx)
# 'Hi'를 'Python 2'로 수정하기
lst[lst.index('Hi2')]="python 2"
print(lst)

# 슬라이싱 이용해서 사본 copy2를 만드세요
# arr이 가리키는 리스트의 주소값을 copy에게 할당하는 것
# arr과 copy는 서로 같은 주소를 갖는다
arr=[1,2,3,4]
copy = arr
copy2 = arr[:]
print(id(copy)) # 주소값
print(id(arr))  # 주소값
print(f'copy={copy}')
print(f'copy2={copy2}')
# copy의 마지막 요소값을 40으로 수정하세요
copy[-1]='40'
print(copy)
print(f'copy={copy}')
print(f'arr={arr}')

# copy2의 위치 2인 곳의 값을 30으로 수정
copy2[2]=30
print(copy2)
print(arr)