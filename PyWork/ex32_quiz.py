# ex32_quiz.py
score_dict = {
    '김자바':[90,80],
    '이합격':[50,77],
    '박이썬':[63,67],
    '고길동':[82,64]
    }
'''
아래와 같은 형태로 출력하기
1 김자바 90 80 Total: 170 Avg: 85.0
2 이합격 50 77 Total: 127
3 박이썬 63 67 Total: 130
4 고길동 82 34 Total: 116
'''
print(score_dict)
for idx, (key,value) in enumerate(score_dict.items()):
    total=sum(value)
    avg=total/len(value)
    print(f'{idx+1} {key} {value[0]} {value[1]} Total:{total} Avg:{avg}')

