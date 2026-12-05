# 4장 문제 3: 문자열 메서드
#
# 할 일: (1)~(7)의 None을 지우고, 문자열 메서드를 써서 식을 만드세요.
# 규칙: 'Hello Python'처럼 답을 직접 쓰지 말고 위 변수에 메서드를 써서 구하세요.
# (답: …)은 식을 계산했을 때 변수에 들어가야 하는 값이에요. 답을 그대로 쓰면 안 돼요.
#
# 채점: python3 exercises/ch04/ex03_methods.py
# 힌트: 강의 4장 "문자열 기능 (메서드)"

raw = '   Hello Python   '
fruit = 'banana'
email = 'runner@test.com'

# (1) raw의 양쪽 공백을 지우는 식을 쓰세요. (답: 'Hello Python')
cleaned = (raw.strip())

# (2) (1)에서 만든 cleaned를 전부 대문자로 바꾸는 식을 쓰세요. (답: 'HELLO PYTHON')
loud = (raw.strip().upper())

# (3) fruit에 'a'가 몇 개 있는지 세는 식을 쓰세요. (답: 3)
a_count = (fruit.count('a'))

# (4) fruit의 'a'를 전부 'o'로 바꾸는 식을 쓰세요. (답: 'bonono')
changed = (fruit.replace('a', 'o'))

# (5) email에 '@'가 들어 있는지 확인하는 식을 쓰세요. in 을 쓰세요. (답: True)
has_at = ('@' in email)

# (6) email에서 '@'의 번호(인덱스)를 찾는 식을 쓰세요. 번호는 0부터 세요. (답: 6)
at_index = (email.find('@'))

# (7) 도전! email에서 '@' 앞부분만 꺼내는 식을 쓰세요. (답: 'runner')
#     (6)에서 구한 at_index와 슬라이싱을 같이 써 보세요.
user_id = (email[0:email.find('@')])

# ───── 채점 코드 ─────
# 여기부터는 채점용이에요. 지금은 읽지 않아도 돼요. (9장에서 배우는 '함수'로 만들었어요)

def check(label, actual, expected):
    if type(actual) == type(expected) and actual == expected:
        print(f'✅ {label}')
    else:
        print(f'❌ {label}  결과: {actual!r}  기대: {expected!r}')

check('cleaned', cleaned, 'Hello Python')
check('loud', loud, 'HELLO PYTHON')
check('a_count', a_count, 3)
check('changed', changed, 'bonono')
check('has_at', has_at, True)
check('at_index', at_index, 6)
check('user_id', user_id, 'runner')
