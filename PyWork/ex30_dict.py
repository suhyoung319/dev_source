# ex30_dict.py
# dict : 딕셔너리
'''
- 순서를 기억하지 않음 (비순서)
- key값과 value값을 매핑하여 저장 (연결배열)
    js => json data {"id": 260106,"name":"홍길동"}
py {key: value}
- key값의 중복은 허용하지 않음
- value값의 중복은 허용한다
- key를 이용해서 요소 추가/수정/삭제도 가능
- key를 이용해서 검색하므로 검색 속도가 빠르다

list => [], tuple => (), dict = {}, set = {}
'''
user1={
    "id":20260106,
    "name":"김철수",
    "Python":"A",
    "Java":"B",
    "DB":"C"
}
print(user1, type(user1))  # <class 'dict'>
# [1] {key : value}
# [2] dict() 함수 이용하는 방법
dic1= dict({'산':'Mountain','바다':'Sea'})
print(dic1)

# user1에서 회원 이름을 찾아 출력하고 그 옆에 파이썬 학점도 같이 출력
print(user1['name'], '파이썬: ', user1['Python'])

# dic1에서 바다에 해당하는 영어 단어를 출력
print(dic1["바다"])

# 딕셔너리 변환하기
# 리스트 속에 튜플이나 리스트 값을 key와 value 나란히 입력하면
# dict()함수를 이용해 딕셔너리로 변환할 수 있다
lst= [('여름','Summer'),('가을','Fall'),(1,'One')]
dic2= dict(lst)
print(dic2, type(dic2)) # <class 'dict'>

dic3= dict(two=2, 셋=3, four='4')
'''
dict(key=value, key2=value, key3=value,...)
주의 : dict()함수 안에 '=' 연산자를 바로 사용하려면 key가 문자열이어야 한다
'''
print(dic3,type(dic3))
print(dic3["셋"])
# print(dic3["One"])    #KeyError: 'one'
'''
딕셔너리에서 key값은
- 정수
- 실수
- 문자열 등 가능하다
- 리스트x => mutable type 변경할 수 있는 타입은 key값으로 사용 불가
'''
'''
# [1] 회원정보를 dict로 선언해서 
key: 이름, 아이디, 비밀번호, 성적
value: 홍길동, hong, tiger, [90,85,77]
'''
inf = dict({'이름': '홍길동', '아이디':'hong', '비밀번호':'tiger','성적':[90,85,77]})
print(inf,type(inf))
print(f'''
이름:{inf['이름']}
아이디:{inf['아이디']}
성적:{inf['성적']}
''')
info=f"""
    이름:{inf.get('이름')}
    아이디:{inf.get('아이디')}
    성적:{inf.get('성적')}
"""
print(info)

# 홍길동의 국어, 영어, 수학 점수를 각각 출력하세요
print(inf["성적"])  # list
print("국어: ",inf["성적"][0])
print("영어: ",inf["성적"][1])
print("수학: ",inf["성적"][2])

print(inf.get('성적')[0])

# print(inf['addr'])  # KeyError: 'addr', key값이 없음
print(inf.get('addr'))  # None값을 반환. 변수.get() 을 쓰면 에러나지 않음
'''
추가 : 변수이름['키']='새로운요소'
수정 : 변수이름['키']='수정할값'
삭제 : del 변수이름['키'] 또는 변수이름.pop('키')
모두 삭제 : 변수이름.clear()
'''
# [1] inf에 우편번호와 주소를 추가하세요 (zipcode, addr)
inf['zipcode'] = '01401'
inf['addr'] = '서울'
print(inf)
# [2] inf에 비밀번호를 삭제하세요 => del
del inf['비밀번호']
print(inf)
# [3] inf에 우편번호를 삭제하세요 => pop()
inf.pop('zip', None)    # zip이라는 키값이 없으면 None을 반환. 에러나지 않음
inf.pop('zipcode')
# [4] inf에 저장된 항목수를 출력하세요 => len()
print('inf에 저장된 항목수: ',len(inf))
# [5] 주소를 '서울 강남구'로 수정후 출력하세요
inf['addr']='서울 강남구'
print(inf)

'''
dict의 모든 키값 추출하기 : keys() 함수
dict의 모든 밸류값 추출하기 : values() 함수
'''
print(inf.keys())
print(inf.values())

# for루프 이용해서 inf에 저장된 "키값 => 밸류값" 형태로 출력하세요
# name => 홍길동 ...
kydict = inf.keys()

for ky in kydict:
    print(f'{ky} => {inf[ky]} or {inf.get(ky)}')

for value in inf.values():
    print(value)    # value값들만 출력. value값으로는 키값을 알아내기 어려움

# items(): 딕셔너리에 저장된 항목들을 반환함
print(inf.items())

# for 루프 이용해서 items() 항목들을 출력하세요
# key***value 형태로 출력하세요
for k, v in inf.items():
    print(f'{k}***{v}')

# inf의 items() 이용해서 출력하되
# name >>> 홍길동
# 이름 >>> hong
# enumerate() 함수 활용
for idx, (key,value) in enumerate(inf.items()):
    print(f'{idx+1} : {key} >>> {value}')