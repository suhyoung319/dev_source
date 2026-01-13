# ex27_list.py
# 리스트 요소 정렬하기: sort()함수 활용
# sorted() 내장함수
# 리스트 요소 정렬하기 : 리스트의 sort() 함수 활용
#                       sorted() 내장함수
score = [65,98,82,43,76,100]
print(score)
score.sort() # 오름차순 정렬
print(score)

score.sort(reverse=True) # 내림차순
print(score)

print("****sorted() 사용시 ****")
nums = [6,3,2,7,1,0]
print(nums)
# sort() : 원본이 정렬됨
# sorted() : 정렬하되, 원본 리스트를 변경하지 않는다.
order_nums=sorted(nums)
print(f"order_nums : {order_nums}")
print(f'nums:{nums}')

# 중첩 리스트 : 리스트 안에 또 다른 리스트가 들어있는 구조
nested = [[1,2],[3,4],[5,6]]
# 2차원 리스트
print(nested)
# 중첩 리스트 + enumerate()활용해 출력
for row_idx, row in enumerate(nested):
    print(f'row[{row_idx}]: {row}')
    for col_idx, col in enumerate(row):
        print(col, end='')
    print()

matrix =[[3,4,5],[1,2,3],[7,8,9]]
# 0번째 행의 합 = 12
# 1번째 행의 합 = 6
# 2번째 행의 합 = 24

for row_idx, row in enumerate(matrix):
    total = sum(row)
    print(f'{row_idx}번째 행의 합= {total}')

# [2] matrix에 저장된 각 요소의 값을 이중 for루프 이용해서 출력
for row in matrix:
    for col in row:
        print(col, end=',')
    print()
print('-'*30)
# [3]
for x,y,z in matrix:
    print(x,y,z)
# [4]
for i in range(len(matrix)):    # 행의 크기만큼
    for j in range(len(matrix[i])):  # 열의 크기만큼
        print(f'matrix[{i}][{j}]= {matrix[i][j]}')