import os
from openai import OpenAI
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

api_key=os.getenv("OPENAI_API_KEY")

#streamlit setup
# 1. title
st.title('ChatBot')
# 2. 초기일 때(브라우저에 화면 처음 표시될 때) : st.session_state(딕셔너리, 기억 기능 부품 관리) 비어 있다. 
#. messages 생성하고 초기화 
if 'messages' not in st.session_state: # True가 된다는 것은 처음 일때다.
    st.session_state['messages']=[{'role':'assistant','content':'How can I help you?'}]
    #세션이 저장이되면 rerun이 되더라도 날라가지 않는다. 
#session: http => 비연결 기능(한번 용청하고 응답하면 연결이 없어전다.) 비연결성
#즉 session => 서버쪽에 연결 유지를 유지를 위한 저장소 로그인을 유지할 필요가 있다. 

#session state란 기억 저장소이다. 
    
# 3. 대화(질문과 답변을 다 대화라 한다.) 기록 출력 
for msg in st.session_state['messages']:
    st.chat_message(msg['role']).write(msg['content'])
    #user role 일때는 오른쪽 

#   4. 사용자 입력을 받아 기록에 추가하고 LLM에 보내고 응답을 생성한다. 
    # 질문 : prompt
    #prompt=st.chat_input() #아무것도 
if prompt := st.chat_input():  #아무것도 없는 것마저 받을 수 도 있어서 null이 아닌 것을 입력 받아야 한다.
     #사용자가 질문을 정상 입력했으면 
      #4.1 client 생성 
    client=OpenAI(api_key=api_key)
      #4.2 session 에 질문을 저장 
    st.session_state.messages.append({'role':'user','content':prompt}) # 딕셔너리라 .으로 접근 가능
    #화면에 질문을 출력
    st.chat_message('user').write(prompt)
    #4.4 LLM에 messages 보내고 답변을 받는다.
    response=client.chat.completions.create(
        model='gpt-4o',
        messages=st.session_state.messages
        
    )
    # 4.5 답변만 추출 저장
    msg=response.choices[0].message.content
    # 4.6 답변에 세션에 답변을 저장
    st.session_state.messages.append({'role':'assistant','content':msg})
    # 웹브라우저 화면에 답변을 출력
    st.chat_message('assistant').write(msg)
