from openai import OpenAI
from dotenv import load_dotenv
import os

#.env 파일을 읽어서 메모리에 적재 
load_dotenv()
api_key=os.getenv('OPENAI_API_KEY')

# client 생성 : 질문을 할 놈을 생성
client=OpenAI(api_key=api_key)

# 질문하고 답변 받는다
# temperature : 답변의 창의성 조절
# 0.1 : 사실적으로 답변 하고 싶을 때 
# 0.8 ~ 1.0 : 창의적 작업을 할 땐 필요 => 소설, 영화, 아이디어 생성
# - messages : 대화 내용을 담은 리스트, {role, content}
# = role : system, user, assistant
# system : 페르소나(성격)나 행동 지침을 설정
# user : 사용자가 입력하는 질문이나 명령 설정
# assistant : AI가 과거에 했던 답변
response=client.chat.completions.create(
    model='gpt-4o', # 답변할 모델을 지정 
    temperature=0.1, # 답변을 생성할 대 무작위성을 조절할 때 쓴다., 0에 가까울 대 안정, 1에 가까울 때 창의적
    messages=[
           {'role':'system','content':'You are a helpful assistance'},
           {'role':'user','content':'2022년 월드컵 우승팀은 어디요?'}
           

    ]
)
print(response) #전체 답변 출력
print('=================================')
print(response.choices[0].message.content) # 메세지만 출력
# response.choices[0].message
# response : 단체 응답 객체
# choices[0] : 응답 후보들의 리스트
# message : 응답 메세지 객체
# content : 메세지안의 실제 응답