import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage, ToolMessage
from langchain_core.tools import tool
from datetime import datetime
import pytz
import os
from dotenv import load_dotenv

# 시간을 넣어주는 함수 
# tool 을 사용하게끔 준비 요청이 들어 갔으면 o => LLM에 보내준다.

load_dotenv()

api_key=os.getenv("OPENAI_API_KEY")
llm=ChatOpenAI(model='gpt-4o')

@tool 
def get_current_time(timezone:str='Asia/Seoul')->str:
    '''현재 시각을 반환하는 함수'''
    tz=pytz.timezone(timezone)
    return datetime.now(tz).strftime('%Y-%m-%d %H:%M:%S')

tools=[get_current_time]
tool_dict={
    'get_current_time':get_current_time}

llm_with_tools=llm.bind_tools(tools)

def get_ai_response(messages):
    response = llm_with_tools.stream(messages)

    gathered=None

    for chunk in response:
        yield chunk

        if gathered is None:
            gathered = chunk
        else:
            gathered += chunk
    
    if gathered.tool_calls:
        st.session_state.messges.append(gathered) 

        for tool_call in gathered.tool_calls:
            selected_tool = tool_dict[tool_call['name']]
            tool_msg = selected_tool.invoke(tool_call)
            print(tool_msg, type(tool_msg))
            st.session_state.messages.append(tool_msg)

        for chunk in get_ai_response(st.session_state.messages):
            yield chunk

# 스트림릿 앱 
st.title("r GPT-4o Langchain Caht")

if "messages" not in st.session_state:
    st.session_state["messages"] = [
        SystemMessage("너는 사용자의 질문에 답하는 유능한 AI 비서이다"),
        AIMessage("How can I help you?")
    ]


for msg in st.session_state.messages:
    if msg:
         if isinstance(msg, SystemMessage):
             st.chat_message("system").write(msg.content)
         elif isinstance(msg, AIMessage):
             st.chat_message("assistant").write(msg.content)
         elif isinstance(msg, HumanMessage):
             st.chat_message("user").write(msg.content)
         elif isinstance(msg,ToolMessage):
             st.chat_message("tool").write(msg.content)

if prompt := st.chat_input():
    st.chat_message("user").write(prompt)
    st.session_state.messages.append(HumanMessage(prompt))

    response=get_ai_response(st.session_state["messages"])

    result = st.chat_message("assistant").write_stream(response)
    st.session_state["messages"].append(AIMessage(result))