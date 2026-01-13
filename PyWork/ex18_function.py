# ex18_function.py
# 내장함수: int(), float(), str(), bool()
#          min(), max(), sum(), abs() ...
print(int(12.345))
print(int(-1.312367))
print(int("456")*2)
print("456"*2) # 문자열문자열

print(float(0))
print(float(-500))
print(str(0.123)*2)

print(bool("False"))
print(bool("True"))
print(bool(0))
print(bool(1))
print(bool(100))
print('============')
print(bool(''))
print(bool(' '))
print(bool('a'))
print(bool(None))

lst=[90,56,82,77,65]
print(lst)
print(f'최대값: {max(lst)}, 최소값: {min(lst)}')
print(f'총합계: {sum(lst)}, 요소개수: {len(lst)}')
print(f'평균점수: {sum(lst)/len(lst)}')

# abs() : 절대값을 반환하는 함수
print(abs(512))
print(abs(-512))