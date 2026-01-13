# ex42_except.py
'''
예외 처리 방법
try:
    예외 발생 가능 코드
except 예외명 as 변수명:
    예외 처리 코드
elsl:
    try절 예외가 발생하지 않았을 경우 실행할 코드
finally:
    반드시 실행해야 하는 코드
--------------------------------------------
- 이 때 except블럭은 여러 개 올 수 있다
- try나 finally는 한 번만'''

print('------프로그램 시작------')
lst=["1",2,3,'4']
try:
    for i in range(4):
        print(lst[i])
    print(10*int(lst[i]))
except IndexError as ex:
    print('인덱스 범위 초과 오류: ', ex)
except Exception as ex:
    print('기타 오류 발생: ',ex)
else:
    print('에러 없이 모든 코드 잘 수행함!!')
finally:
    print('>>반드시 실행되어야 할 코드<<')
    print('------프로그램 종료------')

# 테스트 해보고 발생된 예외를 적절히 처리하세요
# try ~ except ~finally블럭 이용할 것