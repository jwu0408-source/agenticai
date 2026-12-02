import os
from gpt_functions import get_current_time, tools
from openai import OpenAI
from dotenv import load_dotenv
import json


load_dotenv()
api_key=os.getenv('OPENAI_API_KEY')
client=OpenAI(api_key=api_key)


def get_ai_response(messages, tools=None):
    response=client.chat.completions.create(
        model='gpt-4o',
        messages=messages,
        tools=tools,
    )
    return response


messages=[
    {'role':'system','content':'너는 사용자를 도와주는 상담사야'},
]


while True:
    user_input=input('사용자\t: ')
    if user_input =='exit':
        break
    messages.append({'role':'user','content':user_input})


    ai_response=get_ai_response(messages=messages, tools=tools)
    ai_message=ai_response.choices[0].message
    print(ai_message)


    # if → while : GPT가 함수를 또 요청하면 끝날 때까지 반복 처리
    while ai_message.tool_calls:
        # 함수 호출 요청 메시지를 먼저 기록에 추가
        messages.append(ai_message)


        # tool_calls[0] 하나가 아니라 모든 요청 처리
        for tool_call in ai_message.tool_calls:
            tool_name=tool_call.function.name
            tool_call_id=tool_call.id
            arguments=json.loads(tool_call.function.arguments)


            if tool_name=='get_current_time':
                func_result=get_current_time(timezone=arguments['timezone'])
            else:  # 모르는 함수여도 결과는 반드시 돌려줘야 함
                func_result=f'알 수 없는 함수: {tool_name}'


            # role 'function'(구식) → 'tool'(표준), name 대신 tool_call_id로 연결
            messages.append({
                'role':'tool',
                'tool_call_id':tool_call_id,
                'content':func_result,
            })


        ai_response=get_ai_response(messages=messages, tools=tools)
        ai_message=ai_response.choices[0].message


    messages.append(ai_message)
    print(f'AI \t: {ai_message.content}')


print('프로그램 종료')

# import os
# from gpt_functions import get_current_time, tools
# from openai import OpenAI
# from dotenv  import load_dotenv
# import json 

# load_dotenv()

# api_key=os.getenv('OPENAI_API_KEY')
# client=OpenAI(api_key=api_key)

# def get_ai_response(messages,tools=None):
#     response=client.chat.completions.create(
#         model='gpt-4o',
#         messages=messages,
#         tools=tools 
#     ) 
#     return response

# messages=[
#     {'role':'system','content':'너는 사용자를 도와주는 상담사야'},# 시스템(LLM)의 역할 부여
    
# ]

# while True: #무한 반복, 사용자가 'exit' 입력하면 종료
#     user_input=input('사용자\t: ') # 사용자가 키보드 입력한 텍스트를 저장 => LLM 보내기 위해

#     if user_input =='exit':
#         break
#     messages.append({'role':'user','content':user_input}) # 질문

#     ai_response=get_ai_response(messages=messages, tools=tools) # LLM에 messages, tools 까지 넘어간다
#     ai_message=ai_response.choices[0].message
#     print(ai_message) # 답변뿐만 아니라, 호출할 함수, 다양한 정보가 있다.  

#     # 지금부터
#     # 1. 질문(질문, tool)
#     tool_calls=ai_message.tool_calls

#     if tool_calls: # if 조건자리 : 블륏(True, False), 리스트의 경우 값이 있으면 True 
#         tool_name=tool_calls[0].function.name # 실행해 달라고 LLm 선택한 함수, get_current_time 정상이라면 
#         tool_call_id=tool_calls[0].id 

#         #매개변수를 response 추출 
#         arguments=json.loads(tool_calls[0].function.arguments) # America/New_York
        

#         if tool_name=='get_current_time': #함수 호출해서 결과를 다시 LLM에 보내야한다.
#             messages.append({
#                 'role':'function',
#                 'tool_call_id':tool_call_id,  ## 메세지를 LLM 에 보낼때 해당 session 보내기 위해 사용 세션 ID
#                 'name':tool_name,
#                 'content':get_current_time(timezone=arguments['timezone']) # 함수 실행한 결과를 질문으로 넣었다. 
#             })
#             # if가 여러개 일 수 있다. 현재는 get_current_time 함수 1개만 있다. 
#             # llm에 보낸다.
#             #system(너는 상담사야), user(지금 몇 시니?), tool 실행결과 (현재 시간) 까지 LLM에 전달된다. 
#             ai_response=get_ai_response(messages=messages, tools=tools) 
#             ai_message=ai_response.choices[0].message # 
            
#         messages.append(ai_message)
#         #터미널에 출력
#         print(f'AI \t: {ai_message.content}')
# #end while 
# print('프로그램 종료')
                
        
