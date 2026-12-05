# 4장 문제 1: 인덱스와 슬라이싱
#
# 할 일: (1)~(6)의 None을 지우고, word에서 글자를 꺼내는 식을 쓰세요.
# 규칙: 'p'처럼 답을 직접 쓰면 안 돼요. word를 써서 꺼내야 해요.
# (답: …)은 식을 계산했을 때 변수에 들어가야 하는 값이에요. 답을 그대로 쓰면 안 돼요.
#
# 채점: python3 exercises/ch04/ex01_index.py
# 힌트: 강의 4장 "인덱스", "슬라이싱"

word = 'programming'

# (1) word의 첫 글자를 꺼내는 식을 쓰세요. (답: 'p')
first = word[0]

# (2) word의 마지막 글자를 꺼내는 식을 쓰세요. 음수 번호를 써 보세요. (답: 'g')
last = word[-1]

# (3) word의 앞에서 7글자를 잘라 내는 식을 쓰세요. (답: 'program')
front = word[0:7]

# (4) word의 뒤에서 4글자를 잘라 내는 식을 쓰세요. (답: 'ming')
back = word[7:]

# (5) word를 거꾸로 뒤집는 식을 쓰세요. (답: 'gnimmargorp')
reverse = word[-1::-1]

# (6) word의 글자 수를 구하는 식을 쓰세요. (답: 11)
length = len(word)

# ───── 채점 코드 ─────
# 여기부터는 채점용이에요. 지금은 읽지 않아도 돼요. (9장에서 배우는 '함수'로 만들었어요)

def check(label, actual, expected):
    if type(actual) == type(expected) and actual == expected:
        print(f'✅ {label}')
    else:
        print(f'❌ {label}  결과: {actual!r}  기대: {expected!r}')

check('first', first, 'p')
check('last', last, 'g')
check('front', front, 'program')
check('back', back, 'ming')
check('reverse', reverse, 'gnimmargorp')
check('length', length, 11)
