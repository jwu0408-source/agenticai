import os
import json
import streamlit as st
from gpt_function import get_current_time, get_yf_stock_info
from gpt_function import get_yf_stock_history, get_yf_stock_recommendations
from gpt_function import tools
from openai import OpenAI, OpenAIError
from dotenv import load_dotenv

# 1. api_key 메모리 적재
load_dotenv()

# 2. 아래 코드에 사용할 정해진 값들 저장 
MODEL='gpt-4o'
MAX_ROUNDS=5 #질문 1개당 함수 호출 라운드 최대 횟수 지정 
MAX_TURNS=10 # gpt에 보낼 최근 대화(질문) 수 

# 3. 함수 이름 -> 실제 파이썬 함수 연결
# 변수명 대문자이면 상수처럼 처리
# 
FUNCTIONS={
    'get_current_time': get_current_time, #get_current_time:함수객체, 실행가능
    'get_yf_stock_info': get_yf_stock_info,
    'get_yf_stock_history':get_yf_stock_history,
    'get_yf_stock_recommendations':get_yf_stock_recommendations

}

# streamlit 실행에 필요한 함수
# 1. get_client
@st.cache_resource # 한개 오브젝트 생성되서 재사용 된다. 데코레이션 패턴
def get_client():
    return OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

# 2. response
def get_ai_response(messages, tools=None, tool_choice=None):
    # kw(딕셔너리 형태) args(매개변수)
    kwargs={'model':MODEL,'messages':messages, 'tools':tools}

    #tool_choice 값 있으면 True, 없으면 False
    if tool_choice: # True 이면 kwargs 추가
        kwargs['tool_choice']=tool_choice
    return get_client().chat.completions.create(**kwargs)

## **kwargs 딕셔너리를 펼치는 형태
# 3. llm에서 특정 함수 실행을 문자열로 요청
# 요청받아 진짜 실행 => 결과 문자열 => LLM으로 다시 가야 하기 때문에 문자열
def run_tool(tool_call): # tool_call : function name, arguments
    tool_name=tool_call.function.name # 함수명 => 문자열
    func=FUNCTIONS.get(tool_name) # 실행가능한 함수 추출
    #tool_call : name 확인 : get_aaa() 이상한 함수 요청
    if func is None:  # 지정된 함수 이름이 아니다. LLM 실수 
        return f'알수 없는 함수입니다. : {tool_name}'
    #2. arguments  잘못된 경우, LLM 실수
    # 함수 실행중 에러 발생 : try except
    try:
        #해당함수 실행전 args 추출
        args=json.loads(tool_call.function.arguments) # LLm이 만들어준 것
        return str(func(**args))

    except Exception as e: # func(**args)에서 실행시 에러 발생
        # type(e).__name__ : 발생된 에러의 클래스 명
        # e : 상세 에러 정보 
        return f'{tool_name} 실행 오류 : {type(e).__name__}: {e}'

# 4. MAX_TURNS = 10 : 최신 10개의 대환만 저장 
# 13개의 대화를 나누면 맨 위의 3개는 지워짐 message에만 append가 된다. 
def trim_history(messages,max_turns=MAX_TURNS):
    # user_idx : role == user 인 인덱스를 추출 
    # 턴 개수 확인에 사용
    user_idx=[ idx for idx, message in enumerate(messages) if message['role']=='user']

    #max_turns 비교 
    if len(user_idx) <= max_turns:
        return messages # max_turns 보다 작으면 짜를  필요없으니
    # 아래 코드 짜르느느 코드 있어야 한다. 
    # 예 [1,3,8,12]인덱스가 4개이고 max_trun이 2이면 8,12를 가져오고 시작을 -2를 주고 시작한다. 
    # start : user_idx=[1,3,8,12] 였다. max_turns=2 일 경우 
    # start = -2
    start=user_idx[-max_turns]

    # messages[:1] : {
    # 'role' : 'system', 'content':'너는 사용자를 도와주는 상담사야 
    # }
    return messages[:1] + messages[start:] 

    # stream lit
    # 1. 타이틀
st.title('chatbot')

    # 2. client 생성()
try:
        get_client() # OpenAI() 생성 => 키 문제 발생
except OpenAIError as e:
        st.error(f'OpenAI 클라이언트를 생성 못함. 키를 확인하세요 ({e})')
        st.stop() # 실행을 중지  
    # 3.  message 생성 하고 system 추가
if 'messages' not in st.session_state:

        st.session_state['messages']=[{
        'role':'system', 'content': '너는 사용자를 도와주는 상담사야'
    }]

    # 4. 대화 내용(messages)을 브라우저 화면에 출력
    # role 이 user, assistant 이고 content가 None 이 아닐때 출력
for message in st.session_state['messages']:
        # if message['role']=='assistant' or message['role']=='user':
        if message['role'] in ('user','assistant') and message.get('content'):
            st.chat_message(message['role']).write(message['content'])
            
if user_input := st.chat_input(): # True라는 것은 질문 입력하고 엔터, 클릭한 상태 
        # 현재 messages 추출
    messages=st.session_state.messages
        # turn 확인
    turn_start=len(messages) # 턴의 개수 저장 

        #messages에 현재 질문을 추가
    messages.append({'role':'user','content':user_input})

        #브라우저에 질문 표시
    st.chat_message('user').write(user_input)



     
        # LLM 보내고 
    try:
            # 질문하고 답변을 받을 때까지 시간이 걸린다. 
        with st.spinner('답변을 만드는 중.....'):
            #LLm 에 보낸다.
            ai_message=get_ai_response(trim_history(messages),tools=tools).choices[0].message
            rounds=0 # 함수 호출 횟수 저장 하는 변수 선언인데 초기화 0

            while ai_message.tool_calls: # 조건식 자리 tool_calls에 값이 있으면 true
                    #함수 요청을 하고 갔다 왔는데 함수가 또 있다면 True로 다시 실행 없다면 답이 와야한다. 이걸 제어하는게 round다.
                messages.append({#현재 ai_message 에는 함수 요청서가 들어가 있다. 
                         # 현재 요청서(함수 실행, LLM-> Client)를 messages 추가
                        'role':'assistant',
                        'content':ai_message.content, #일반적으로 None 이다. "찾아서 답변.."
                        # tc.model_dump(): ChatCompletionMessageToolCall object => 딕셔너리 변환
                        # [{id function.name, function.arguments},{},{}]
                        'tool_calls':[tc.model_dump() for tc in ai_message.tool_calls]
                    
                       })
                    # 함수 실행 
                for tool_call in ai_message.tool_calls:
                         func_result=run_tool(tool_call)# 함수 한번 실행, LLM 보내려고
                         #LLM에 보내려면 messages append 해야 한다.
                         messages.append({
                              'role':'tool', # LLM에게 지금부터 함수 실행 결과를 보낼께 ! 
                              'tool_call_id':tool_call.id, # 요청 아이디를 명시해야 한다. 누구한테 보내야할지를 모른다. 
                              'content':func_result
                         })
                rounds += 1
                choice='none' if rounds >=MAX_ROUNDS else None
                    # LLM에 보내야 한다. get_ai_response(message, tools, tool_choice)
                ai_message=get_ai_response(
                         trim_history(messages),
                         tools=tools, # import tools 다.
                         tool_choice=choice
                    ).choices[0].message
                 # end while
            # end with
        # end try

    except OpenAIError as e: # except 들어왔다는 것은 에러 발생, 정상 되지 않았ㄷ.ㅏ
             #위에서 append 한 것들 다 삭제
        del messages[turn_start:]
        st.error(f'GPT 호출 중 오류 발생 다시 질문하세요({type(e).__name__}: {e})')
        st.stop()
        # end except
        # 여기부터 코드 정상처리 상태 => 답변 정상 처리
    answer=ai_message.content or '(응답이 비어 있습니다. 다시 질문해 주세요)'
    messages.append({'role':'assistant','content': answer})
        # 답변을 화면 출력
    st.chat_message('assistant').write(answer)


        
