import os
import json
from dotenv import load_dotenv
import streamlit as st 
from openai import OpenAI
from gpt_functions import get_current_time, tools

load_dotenv()
api_key=os.getenv('OPENAI_API_KEY')
client=OpenAI(api_key=api_key)

def get_ai_response(messages, tools=None):
    response=client.chat.completions.create(
        model='gpt-4o',
        messages=messages,
        tools=tools
    )
    return response

st.title('Chatbot')

if 'messages' not in st.session_state:
    st.session_state['messages']=[{
        'role':'system','content':'너는 사용자를 도와주는 상담사야'
    },]

# 대화 내용을 화면에 출력
# {'role' : 'user', 'content' : 지금 몇시니?}
# {'role':'assistant', 'content':'서울시'}
for message in st.session_state['messages']:
    if message['role']=='assistant' or message['role']=='user':
        st.chat_message(message['role']).write(message['content'])

if user_input := st.chat_input(): # 사용자 입력(질문) 받기, :=대입하고 비교까지 진행
        st.session_state['messages'].append({
             'role':'user', 'content':user_input # 질문 메세지에 추가
        })
        st.chat_message('user').write(user_input) # 질문이 화면에 출력 

        ai_response=get_ai_response(messages=st.session_state['messages'],tools=tools)
        # message 추출, 대입 => content[답변], tool_calls=[]
        ai_message=ai_response.choices[0].message

        print(ai_message)
# tool_calls
        tool_calls=ai_message.tool_calls # [런던,파리,베를린] 함수 호출, '안녕'질문 => 함수
        
        if tool_calls: #True 인 경우 : 함수 호출이 있어야 하는 경우 
            st.session_state['messages'].append(ai_message)   # 함수 호출을 횟수만큼 반복해서 실행하고 실행결과를 messages 추가 
            for tool_call in tool_calls: 
                  #함수 명을 추출 
                  tool_name=tool_call.function.name
                  tool_call_id=tool_call.id
                  arguments=json.loads(tool_call.function.arguments)  # json을 
                  
                  if tool_name=='get_current_time': ## 각 ID별로 요청한 것을 ID 별로 받아야한다.
                     st.session_state['messages'].append({
                       'role':'tool', # 'role' : 'function'
                       'tool_call_id':tool_call_id, #그래서 for문이 여기서 3번을 돈다. 
                       'name':tool_name,
                       'content':get_current_time(timezone=arguments['timezone'])

                       
                    })

        st.session_state['messages'].append({ ## if를 주었기 때문에 저자는 이 코드를 사용했다 어떻게든 답변을 받으려고 
             #별로 좋지 못한 코드다. 
             'role':'system',
             'content':'이제 주어진 결과를 바탕으로 답변할 차례다.'
        })
        # response
        ai_response=get_ai_response(messages=st.session_state['messages'],tools=tools)
        ai_message=ai_response.choices[0].message

    # 최종 답변 저장 
        st.session_state['messages'].append({
         'role':'assistant',
         'content':ai_message.content #답변 
    })

    # 브라우저에 답변 출력
        st.chat_message('assistant').write(ai_message.content)        
               

