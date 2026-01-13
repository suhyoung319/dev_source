# ex46_quiz.py
# [1] 100부터 600까지 100단위로 건너뛰기한 
# 정수를 'numbers.txt'파일에 줄 단위로 쓰세요
# 100
# 200
# 300
num= list(range(100,700,100))
fnum='numbers.txt'
with open(fnum, 'w', encoding='utf-8') as f:
    for n in num:
        f.write(str(n) + "\n")
# [2] 'numbers.txt'파일을 읽어서 해당 파일에
# 저장돼 있는 모든 숫자의 합계와 평균을 구해 출력하세요
with open('numbers.txt', 'r') as f:
    nums = [int(line) for line in f if line.strip()]
print(f'합계: {sum(nums)}, 평균: {sum(nums)/len(nums)}')
# [3] story.txt파일을 읽어서 모두 대문자로 변환하여
# 콘솔에 출력하세요
with open('story.txt','r',encoding='utf-8') as f:
    sizeup= f.read()
    print(sizeup.upper())
# [4] input('검색할 단어 입력>>')으로 입력받은 단어가
# story.txt 파일에 총 몇 번 등장하는지 계산하세요
search = input('검색할 단어를 입력: ')
