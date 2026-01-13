'''
Person클래스
- no, name
- show_info() 구성하세요

Student클래스에서
Person을 상속받고
- cname추가하세요
- show_info() 오버라이딩 하세요

'''
class Person:
    def __init__(self, no=1,name="아무개"):
        self.no = no
        self.name=name

    def show_info(self):
        return f'''이 름: {self.name}'''    
    def input_info(self):
        self.name = input('이름을 입력하세요: ')
        self.no