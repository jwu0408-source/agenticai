#백설공주에 나오는 마법 거울 페르소나 부여챗
import os #운영체제 관련 모듈
from openai import OpenAI # openai 회사 서버에 연결해서 처리 담당
from dotenv import load_dotenv # .env 파일을 읽어서 메모리에 적재



#api_key loading 
load_dotenv()
#api_key = os.getenv('OPENAI_API_KEY')
client=OpenAI(api_key=os.getenv('OPENAI_API_KEY')) # api키가 딕셔너리 형태로 올라간다. 

# 2.OpenAI 오브젝트 생성 => 메소드 사용 가능, 키 필요

# 3. 채팅
# clien : 질문(request) => server(LLM) : 답변 생성 => server(LLM) 반환 (respponse) => 받는놈
response=client.chat.completions.create(
      model='gpt-4o', # 답변을 생성할 LLM
      temperature=0.9, #0.9 창조적 답변 가능
    
      messages=[
          {'role':'system','content':'너는 the lord of the ring의 사우론이야. 그 이야기의 캐릭터에 부합하게 답변해줘'},
          {'role':'user','content':'세상에서 무엇이 제일 귀중하니?'}

      ]
) 
# 4. 답변 출력 
print(response.choices[0].message.content)
