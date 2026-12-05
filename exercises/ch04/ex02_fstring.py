# 4장 문제 2: f-string으로 문장 만들기
#
# 할 일: (1)~(5)의 None을 지우고, 위 변수를 넣은 f-string을 쓰세요.
# 규칙: '민지'나 7.5처럼 값을 직접 쓰지 말고 변수를 넣으세요.
#       만들어진 문장이 답과 띄어쓰기까지 똑같아야 해요.
# (답: …)은 식을 계산했을 때 변수에 들어가야 하는 값이에요. 답을 그대로 쓰면 안 돼요.
#
# 채점: python3 exercises/ch04/ex02_fstring.py
# 힌트: 강의 4장 "f-string: 문자열에 변수 넣기", "소수점 자릿수 정하기"

name = '민지'
km = 7.5
minutes = 42
price = 1500
count = 4
ratio = 2 / 3

# (1) name을 넣어 인사 문장을 만드세요. (답: '민지님 안녕하세요')
greeting = (name + '님 안녕하세요')

# (2) name, km, minutes를 넣어 기록 문장을 만드세요. (답: '민지님이 7.5km를 42분 동안 달렸어요')
record = (f'{name}님이 {km}km를 {minutes}분 동안 달렸어요')

# (3) price와 count를 곱한 값을 넣어 합계 문장을 만드세요. (답: '합계: 6000원')
total = (f'합계: {price * count}원')

# (4) ratio를 소수점 아래 2자리로 넣어 문장을 만드세요. (답: '비율: 0.67')
ratio_text = (f'비율: {ratio:.2f}')

# (5) km를 소수점 아래 2자리로 넣어 문장을 만드세요. (답: '거리: 7.50km')
km_text = (f'거리: {km:.2f}km')

# ───── 채점 코드 ─────
# 여기부터는 채점용이에요. 지금은 읽지 않아도 돼요. (9장에서 배우는 '함수'로 만들었어요)

def check(label, actual, expected):
    if type(actual) == type(expected) and actual == expected:
        print(f'✅ {label}')
    else:
        print(f'❌ {label}  결과: {actual!r}  기대: {expected!r}')

check('greeting', greeting, '민지님 안녕하세요')
check('record', record, '민지님이 7.5km를 42분 동안 달렸어요')
check('total', total, '합계: 6000원')
check('ratio_text', ratio_text, '비율: 0.67')
check('km_text', km_text, '거리: 7.50km')
