# ex40_module.py
# D:\dev_source\testPkg ==> 프로젝트 외부에 있는 패키지를 가져와보자
import sys
sys.path.append('D:/dev_source/')
import testPkg.myclock as mc

print(mc.getToday())
# 외부 패키지 경로를 시스템의 고급 설정 환경변수 path 추가해야 함