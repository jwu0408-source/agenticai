import os
from openai import OpenAI
from dotenv import load_dotenv

# 1. .env 파일 로드 및 API 키 설정
load_dotenv()
api_key = os.getenv('OPENAI_API_KEY')

# 2. 요약 함수 정의
def summary_txt(file_path: str) -> str: 
    # client 생성 
    client = OpenAI(api_key=api_key)

    # 파일 읽기 (일반 텍스트 파일만 가능)
    with open(file_path, 'r', encoding='utf-8') as f:
        txt = f.read()

    # 시스템 프롬프트 생성
    system_prompt = f''' 
    너는 다음 글을 요약하는 봇이다. 아래 글을 읽고,
    저자의 문제 인식과 주장을 파악하고, 주요 내용을 파악하라.
    # 제목
    ## 저자의 문제 인식(15문장 이내)
    ## 저자의 해결 방법(15문장 이내) 
    ## 저자 소개
    ================= 이하 텍스트 ===================
    {txt}  
    '''
    
    # LLM 에 질문을 보내고 답변을 받는다. 
    response = client.chat.completions.create(
        model='gpt-4o',
        temperature=0.1,
        messages=[
            {'role': 'system', 'content': system_prompt}
        ]
    )

    return response.choices[0].message.content

# 3. 실행 및 함수 호출
# ※ 주의: 본 코드는 텍스트 파일(.txt) 전용이므로 확장자를 수정하거나 txt 파일 경로를 넣어주세요.
file_path = r'C:\big21\agentic_ai\chap04\output\과정기반 작물모형을 이용한 웹 기반 밀 재배관리 의사결정 지원시스템 설계 및 구축_with_processing.txt'

# 함수 호출 시 괄호()와 인자(file_path)를 반드시 포함해야 합니다.
summary_result = summary_txt(file_path)

# 결과 출력
print(summary_result)


