import os # 외장 모듈
from openai import OpenAI
from dotenv import load_dotenv


# 1. loading
load_dotenv() 

# 2. client
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

#대화 반복
while True: # while 조건식: 조건식 True 반복한다. => 무한 대ㅗ하
    # 3.1 질문 생성 : 터미널에서 처리
    user_input=input('사용자 : ')#키보드로 입력 받겠다. => 질문

    if user_input == 'exit':
        break # while 종료 => 챗팅 종료, 프로그램 종료, 아래 코드 실행 안된다. 

    # 3.2 질문 보내고 답변 받아서 출력 
    response=client.chat.completions.create(
        model='gpt-4o',
        temperature=0.9,
        messages=[
            {'role':'system', 'content':'너는 사용자를 도와주는 상담사야'},
            {'role':'user','content':user_input} # exit 아니면 질문이 된다.
        ]
    )
    # 3.3 답변 출력,현재 while 문 안에서 출력
    print(f'AI : {response.choices[0].message.content}')
    #while end
print('프로그램(채팅) 종료')
