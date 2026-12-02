import os 
from openai import OpenAI
from dotenv import load_dotenv
# 1. loading
load_dotenv()
# 2. 
client=OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

# 3. 질문(message)하고 답변(message)을 반환하는 함수 선언
def get_ai_response(messages): 
    response=client.chat.completions.create(
        model='gpt-4o',
        temperature=0.9,
        messages=messages, #대화 로그
        )
    return response.choices[0].message.content


# 4. 페르소나 지정
messages=[
    {'role':'system', 'content':'너는 사용자를 도와주는 상담사야'}

]

# 5. 채팅 진행
while True:
    user_input=input('사용자 : ')

    if user_input == 'exit':
        break
    # 위에 있는 페르소나에 질문 추가    
    messages.append({'role':'user','content':user_input})
    # 함수 호출해서 답변을 반환 받았다.
    ai_response=get_ai_response(messages=messages)
    #답변도 messages 추가해야 한다. messages 에 계속 추가하는게 기억 
    messages.append({'role':'assistant','content':ai_response})

    print(f'AI : {ai_response}') # 답변은 여기서 출력
    #while end
print('프로그램(채팅) 종료')