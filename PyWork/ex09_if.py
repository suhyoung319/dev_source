# ex09_if.py
'''
[1]
국어, 영어, 수학 점수를 입력받아 합계점수와 평균점수를 구해 출력하기
평균점수가 >=90: A학점
평균점수가 80점대면: B학점
평균점수가 70점대면: C학점
평균점수가 60점대면: D학점
나머지: F학점
-------------------
국어    영어    수학
-------------------
99      91      95
-------------------
합계점수:   점
평균점수:   점
학점: A

[2]
위에 입력받은 점수들 중 최소 점수를 구해서 과목명과 함계 출력하세요.
ex) 최소 점수: 영어 91점
'''

kor = int(input('국어점수 입력: '))
eng = int(input('영어점수 입력: '))
mat = int(input('수학점수 입력: '))
total= kor + eng + mat
avg= (kor + eng + mat)/3
# \t는 텝키만큼 공백
s=f'''
---------------------
국어\t영어\t수학
---------------------
{kor}점\t{eng}점\t{mat}점
---------------------
'''
print(s)
print(f'합계점수: {total}점')
print(f'평균점수: {avg}점')
if 90<=avg:
    print('학점: A')
elif 80<=avg<90:
    print('학점: B')
elif 70<=avg<80:
    print('학점: C')
elif 60<=avg<70:
    print('학점: D')
else:
    print('학점: F')

min_score = kor
min_subject = '국어'

if eng < min_score:
    min_score = eng
    min_subject = '영어'

if mat < min_score:
    min_score = mat
    min_subject = '수학'

print(f'최소 점수: {min_subject} {min_score}점')

max_score = kor
max_subject = '국어'

if eng > max_score:
    max_score = eng
    max_subject = '영어'

if mat > max_score:
    max_score = mat
    max_subject = '수학'

print(f'최고 점수: {max_subject} {max_score}점')