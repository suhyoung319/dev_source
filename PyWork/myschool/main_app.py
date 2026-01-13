# main_app.py
'''
project/
 ├─ school/  => 패키지
 │    ├─ __init__.py
 │    ├─ person.py ==> 부모 클래스 Person클래스 [x]
 │    ├─ student.py ==> Student
 │    └─ teacher.py ==> Teacher
 │
 └─ main_app.py# school 패키지 사용하여 CRUD 실행
 http://bit.ly/data-pynote

 ### Student 클래스(자식)
- 속성 : student_id(학번), name(이름), cname(학급명)
- 메서드 : 
`input_info()` : input()이용해서 학번/이름/학급명을 입력받는 함수
`show_info()` : 학생정보를 문자열로 반환하는 메소드

 ### Teacher 클래스(자식)
- 속성 : t_id(교번), name(이름), subject(담당과목)
- 메서드 : 
`input_info()` : input()이용해서 교번/이름/과목을 입력받는 함수
`show_info()` : 교사정보를 문자열로 반환하는 메소드

### main_app.py에서
메뉴구성
1. 등록===>서브 메뉴를 보여준다
    ---등록-----------------
    1. 학생  2. 교사 3.상위 메뉴
    ------------------------
    1번 선택하면 학생정보 입력받기(학번/이름/학급)
    2번 선택=>교사정보 입력받기(교번/이름/과목)
    =>입력받은 값을 각 객체(Student/Teacher객체)에 저장한 후
    객체를 list에 저장
2. 출력
    =>모든 학생과 교사 정보를 출력    

'''
# main_app.py
from student import Student
from teacher import Teacher

students = []
teachers = []

while True:
    print("""
    메뉴구성
    1. 등록
    2. 출력
    3. 검색
    4. 삭제
    9. 종료
    """)
    a = input("메뉴 번호를 선택하세요 : ")

    # 1. 등록
    if a == "1":
        print("""
        ---등록---
        1. 학생
        2. 교사
        3. 상위 메뉴
        """)
        b = input("선택 : ")

        if b == "1":
            s = Student("", "", "")
            s.input_info()
            students.append(s)

        elif b == "2":
            t = Teacher("", "", "")
            t.input_info()
            teachers.append(t)

        elif b == "3":
            continue

    # 2. 출력
    elif a == "2":
        print("\n--- 학생 정보 ---")
        for s in students:
            s.show_info()

        print("\n--- 교사 정보 ---")
        for t in teachers:
            t.show_info()

    # 3. 검색
    elif a == "3":
        print("""
        ---검색---
        1. 학생
        2. 교사
        """)
        b = input("선택 : ")

        if b == "1":
            sid = input("검색할 학번 : ")
            found = False
            for s in students:
                if s.student_id == sid:
                    s.show_info()
                    found = True
                    break
            if not found:
                print("해당 학생이 없습니다.")

        elif b == "2":
            tid = input("검색할 교번 : ")
            found = False
            for t in teachers:
                if t.t_id == tid:
                    t.show_info()
                    found = True
                    break
            if not found:
                print("해당 교사가 없습니다.")

    # 4. 삭제
    elif a == "4":
        print("""
        ---삭제---
        1. 학생
        2. 교사
        """)
        b = input("선택 : ")

        if b == "1":
            sid = input("삭제할 학번 : ")
            for s in students:
                if s.student_id == sid:
                    students.remove(s)
                    print("학생 정보 삭제 완료")
                    break
            else:
                print("해당 학생이 없습니다.")

        elif b == "2":
            tid = input("삭제할 교번 : ")
            for t in teachers:
                if t.t_id == tid:
                    teachers.remove(t)
                    print("교사 정보 삭제 완료")
                    break
            else:
                print("해당 교사가 없습니다.")

    # 9. 종료
    elif a == "9":
        print("프로그램 종료")
        break
