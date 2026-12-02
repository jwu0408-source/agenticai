# from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage


llm = ChatOllama(model="deepseek-r1:4b")


messages = [
    SystemMessage("너는 사용자를 도와주는 상담사야. 한국어로만 답변해줘."),
]


while True:
    user_input = input("사용자: ")


    if user_input == "exit":
        break
   
    messages.append(
        HumanMessage(user_input)
    )  
   
    response = llm.stream(messages)
    #②
    ai_message = None
    for chunk in response:
        print(chunk.content, end="")
        if ai_message is None: #첫번째 청크를 메세지 추가
            ai_message = chunk 
        else:
            ai_message += chunk # 두번째 청크부터는 옆으로 붙이기 
    print('') # 줄바꿈 
    #③
    # message_only = ai_message.content.split("</think>")[-1].strip()
    messages.append(AIMessage(ai_message))


    # print("AI: " + response.content)
