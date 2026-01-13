# Account.py
# 캡슐화 예제
class Account:
    money=10 #잔액 10만원
    name=None #예금주
    accNo=None #계좌번호

class TopAccount:
    # 캡슐화를 하자
    def __init__(self, no, name, bal):
        self.__accNo = no
        self.__name = name
        self.__money = bal
    # 캡슐화된 데이터를 변경할 수 있는 메소드 추가=>setter
    def setName(self, name): # setXXX 매개변수를 받는다
        self.__name = name
    def setMoney(self, money): #저축/인출하는 메소드
        self.__money += money     

    # 캡슐화된 데이터를 꺼내는 메소드 추가 =>getter  getXXX 값을 반환한다
    def getName(self):
        return self.__name
    def getAccNo(self):
        return self.__accNo
    def getMoney(self):
        return self.__money


    def showInfo(self):
        info=f'''
        ****계좌 정보**************
        계좌번호: {self.__accNo}
        예 금 주: {self.__name}
        예금잔액: {self.__money:,}만원
        ***************************
        '''
        return info