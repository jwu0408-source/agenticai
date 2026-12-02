from datetime import datetime
import pytz # 파이썬에서 타임존을 다루는 라이브러리


# 파이썬은 객체지향 언어다 => 모든 변수는 클래스에서 만들어진 오브젝트
# 파이썬의 최상위 클래스가 있다 : object(), 이 클래스 안에  __str__() 존재한다
# 최상의 클래스 하는냐? : 파이썬에 있는 모든 오븐젝트는 object() 무조건 상속받는다.
# 상속 : 가져다 쓴다


# 질문 : 지금 뉴욕은 몇시야? => LLM => get_c_t() 호출해줘
# 이 매개변수(timezone:뉴욕) 값을  LLM이 만들어 보내준다=> 꺼내고 함수에 넣어서 실행하고 LLM 에 보낸다
# def get_current_time(): # 매개변수 없다.
def get_current_time(timezone:str='Asia/Seoul'): # 매개변수로 timezone : str='Asia/Seoul'
    # 타임존 설정 : 디폴트 => 서울
    tz=pytz.timezone(timezone) # 타임존 설정
    # now=datetime.now()
    now=datetime.now(tz).strftime('%Y-%m-%d %H:%M:%S')
    # 테스트용, 테스트 끝나면 주석 처리 필요
    # print(문자열) => 화면 출력
    # now 는 문자열이 아니다, 숫자다
    # now 오브젝트안에 __str__() 메소드가 숫자를
    # "연월일 시분초:마이크로" 형태의 문자열로 변환하는 메소드
    # print(now.__str__())
    print(now)
    return now


tools=[
    {
        'type':'function',
        'function':{
            'name':'get_current_time',
            'description':'현재 날짜와 시간을 반환합니다.',
            'parameters':{
                'type':'object',
                'properties':{
                    'timezone':{
                        'type':'string',
                        'description':'현재 날짜와 시간을 반환할 타임존을 입력하세요.(예:Asia/Seoul)'
                    },
                },
                'required':['timezone'],
            },
        }
    },

    {
        'type': 'function',
        'function': {
            'name': 'web_search',
            'description': '실시간 뉴스, 날씨, 주가, 인물 정보 등 최신 인터넷 정보를 검색합니다.',
            'parameters': {
                'type': 'object',
                'properties': {
                    'query': {
                        'type': 'string',
                        'description': '인터넷 검색창에 입력할 핵심 검색어 키워드 (예: "오늘 서울 날씨", "삼성전자 주가")'
                    },
                },
                'required': ['query'],
            }
        }
    }
]


if __name__=='__main__': # 직접 실행할 때 True, import 할 때는 False
    get_current_time('America/New_York') # 테스트 용 코드

# from datetime import datetime
# import pytz # 파있너에서 타임본을 다루는 라이브러리 

# #파이썬은 객체지향 언어다. => 모든 변수는 크래스에서 만들어진 오브젝트
# # 파이썬은 최상위 클래스가 있다.: object(), 이 클래스 안에 __str__() 존재한다.
# # 최상의 클래스 하나냐? : 파이썬에 있는 모든 오브젝트는  object() 무조건 상속받는다. 
# # 상속 : 가져다 쓴다. 


# # 질문 : 지금 뉴욕은 몇시야? => LLM => get_c_t() 호출해줘, 이 매개변수 값으로 호출해줘
# # 이 매개변수(timezone:뉴욕) 값을 LLM이 만들어 보내준다. => 꺼내고 함수에 넣어서 실행하고 LLM 에 보낸다. 
# #def get_current_time(): #매개 변수 없다.
# def get_current_time(timezone:str='Asia/Seoul'):  # 매개변수로 timezone : str='Asia/Seoul'
#     # 타임존 설정 : 디폴트 => 서울
#     tz=pytz.timezone(timezone) # 타임 존 설정
#     # now=datetime.now()
#     now=datetime.now(tz).strftime('%Y-%m-%d %H:%M:%S')
#     #테스트용, 테스트 끝나면 주석 처리 필요
#     # print(문자열) => 화면 출력
#     # now는 문자열이 아닌다 숫자다.
#     # now 오브젝트안에 __str__() 메소드가 숫자를
#     # "연원일 시분초: 마이크로" 형태의 문자열로 변환하는 메소드
#     #print(now.__str__())
#     return now
# tools=[
#     {
#     'type':'function',
#     'function':{
#        'name' : 'get_current_time',
#        'description':'현재 날짜와 시간을 반환합니다.',
#         'parameters':{
#             'type':'object',
#             'properties': {

#             'timezone':{
#                 'type':'string',
#                 'description':'현재 날짜와 시간을 반환할 타임존을 입력하세요.(예: Asia/Seoul)'
#                     },
#                 },
#                 'required':['timezone'],
#             }
#         }
#     },
# ]


# if __name__=='__main__': ## 직접 실행할 때  True가 된다. import 할 때는 False 
#     get_current_time() # 테스트용 코드
   
