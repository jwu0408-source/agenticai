import os ## 파일 경로에서 파일명을 추출하기위해서 바로쓴다. 
import pymupdf ## pdf를 읽는 라이브러리 


# 1. pdf 파일 경로(위치) 저장
pdf_file_path = 'C:/big21/agentic_ai/chap04/data/과정기반 작물모형을 이용한 웹 기반 밀 재배관리 의사결정 지원시스템 설계 및 구축.pdf'
doc = pymupdf.open(pdf_file_path) 
## pdf 파일을 열어-document 객체를 생성 
## 객체는 페이지 단위로 읽은 리스트를 가지고 있다. 
## open 을 하면 close를 해야한다. 메모리 누수 문제가 생긴다. (책에서는 하지 않음) 
## docs라고 구분해주는 게 좋더.

#전체 텍스트를 저장하는 변수 선언 (초기값을 주어야 한다. [하지만 전체를 넣을거기 때문에])
full_text = '' # 빈 문자열을 대입 -> 대입해야 변수가 생성된다. 


# 2. docs : 문서, 문서 : [페이지,페이지,페이지,페이지,,]
for page in doc: # 페이지 객체가 생성된다. 
    text=page.get_text() # 페이지마다 텍스트 추출
    full_text += text #누적 
#C:\big21\agentic_ai\chap04\data\과정기반 작물모형을 이용한 웹 기반 밀 재배관리 의사결정 지원시스템 설계 및 구축.pdf

# print(full_text) # 전체 텍스트를 출력


# pdf_file_path 파일에서 파일명만 추출 os.path
# 과정기반 작물모형을 이용한 웹 기반 밀 재배관리 의사결정 지원시스템 설계 및 구축.pdf
pdf_file_name = os.path.basename(pdf_file_path) #경로(path)에서 마지막 부분만 추출 

# pdf_file_name = # 과정기반 작물모형을 이용한 웹 기반 밀 재배관리 의사결정 지원시스템 설계 및 구축.pdf
pdf_file_name = os.path.splitext(pdf_file_name)[0] 
print(pdf_file_name)
# 과정기반 작물모형을 이용한 웹 기반 밀 재배관리 의사결정 지원시스템 설계 및 구축.pdf
#.을 기준으로 나누게 된다. 2개의 요소가 있는 리스트가 나눈다. pdf부분은 필요없으니 [0]으로 제목만
#결과: pdf_file_name =과정기반 작물모형을 이용한 웹 기반 밀 재배관리 의사결정 지원시스템 설계 및 구축


# 3. txt 파일에 변환된 텍스트들을 저장
txt_file_path = f'chap04/output/{pdf_file_name}.txt' ## 많이쓰는 기법  앞에 C:/big21/agentic_ai 가 생략되어있다. 
with open(txt_file_path, 'w', encoding='utf-8') as f:
    f.write(full_text) # 전체 텍스트를 해당 텍스트파일에 저장한다.
