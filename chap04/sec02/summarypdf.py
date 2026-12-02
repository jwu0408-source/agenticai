import os 
from openai import OpenAI
from dotenv import load_dotenv
import pymupdf

# 1. 키를 메모리 적재
load_dotenv()


# 2.
#텍스트를 받아서 LLM 보내고 요약 텍스트 반환하는 함수다.  
def summarize_txt(file_path:str)->str:
    api_key=os.getenv('OPENAI_API_KEY')
    client=OpenAI(api_key=api_key)

    #텍스트 파일 읽기 
    with open(file_path,'r',encoding='utf-8') as f:
        txt = f.read()
    #요약을 위한 시스템 프롬프트 생성
    system_prompt=f''' 
    너는 다음 글을 요약하는 봇이다.
    아래 글을 읽고, 저자의 문제 인식과 주장을 파악하고,
    주요 내용을 요약하라.

    # 제목 
    ## 저자의 문제의식과 주장
    ## 저자 소개
    ## 요약 마무리 될 경우 마지막에 "요약성공"이라고 남겨라
    ================== 이하 텍스트 ==================
    {txt} 
    '''    
    # 요약 진행 : 
    response=client.chat.completions.create(
        model='gpt-4o',
        temperature=0.1,
        messages=[
            {'role':'system','content':system_prompt}
        ]

    )
    return response.choices[0].message.content # 답변만 반화
# end summarize_txt #항상 명시



# PDF 파일 읽어서 text 추출 
# 매개변수 => pdf_file_path (PDF 파일 저장 위치)
# 매개변수? 함수 실행에 필요한 재료를 지정

def pdf_to_text(pdf_file_path:str)->str: #필요한 순서대로 만드는 것이 원칙이여서 이 함수가 원래는 위에서 쓰는 것이지만 여기서는 getenv를 설명하기 ㅜ이해 나중에 코딩
    # 1. document 추출 
    document=pymupdf.open(pdf_file_path)    
    header_height=80
    footer_height=80

    full_text=''
    for page in document:
        rect=page.rect
        text=page.get_text(clip=(
            0,header_height,rect.width,rect.height-footer_height
        ))
        full_text += text + '\n-----------------\n'

        #파일명 추출
        pdf_file_name=os.path.basename(pdf_file_path)
        pdf_file_name=os.path.splitext(pdf_file_name)[0]

        txt_file_path=f'chap04/output/{pdf_file_name}_01.txt'
        with open(txt_file_path,'w',encoding='utf-8') as f:
            f.write(full_text)
        return txt_file_path # 텍스트가 저장된 저장된 파일명

# end pdf_to_text

# 위 두 함수를 실행하는 함수 
# 순서 : 1. pdf_to_text()를 호출 -> 2. summarize_txt(text_file)
# def summarize_pdf(pdf 파일 경로, 최종 파일 경로)
def summarize_pdf(pdf_file_path:str,output_file_path:str):
    # 1. pdf -> txt : pdf_to_text(pdf_file_path)
    summary=summarize_txt(pdf_to_text(pdf_file_path))
    # 2. summary 저장 
    with open(output_file_path,'w', encoding='utf-8') as f:
        f.write(summary)


if __name__ == '__main__':
    pdf_file_path=r'C:\big21\agentic_ai\chap04\data\과정기반 작물모형을 이용한 웹 기반 밀 재배관리 의사결정 지원시스템 설계 및 구축.pdf'
    summarize_pdf(pdf_file_path, 'chap04/output/crop_model_summary2.txt')



# 함수 호출 시 괄호()와 인자(file_path)를 반드시 포함해야 합니다.
