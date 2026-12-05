# 4장 문제 4: 나누고 합치기
#
# 할 일: (1)~(5)의 None을 지우고, split, join, 형변환을 써서 식을 만드세요.
# 규칙: 답을 직접 쓰지 말고 위 변수(date, sentence, score_text)로 구하세요.
# (답: …)은 식을 계산했을 때 변수에 들어가야 하는 값이에요. 답을 그대로 쓰면 안 돼요.
#
# 채점: python3 exercises/ch04/ex04_split_join.py
# 힌트: 강의 4장 "나누기와 합치기"

date = '2026-11-04'
sentence = '나는 매일 파이썬을 공부한다'
score_text = '85 92'

# (1) date를 '-' 기준으로 나누는 식을 쓰세요. (답: ['2026', '11', '04'])
parts = (date.split('-'))

# (2) (1)에서 만든 parts를 '/'로 이어 붙이는 식을 쓰세요. (답: '2026/11/04')
slash_date = ('/'.join(parts))

# (3) date에서 '-'를 모두 지운 문자열을 만드는 식을 쓰세요. (답: '20261104')
#     방법이 두 가지 있어요: replace 또는 split + join
compact = (''.join(parts))

# (4) sentence를 띄어쓰기로 나눈 뒤, 두 번째 단어를 꺼내는 식을 쓰세요. (답: '매일')
second_word = (sentence.split()[1]) 

# (5) score_text에 든 두 점수를 정수로 바꿔 더하는 식을 쓰세요. (답: 177)
#     한 줄에 다 쓰기 어려우면 TODO 자리에 변수를 더 만들어도 돼요.
# TODO

score_sum = (int(score_text.split()[0]) + int(score_text.split()[1]))

# ───── 채점 코드 ─────
# 여기부터는 채점용이에요. 지금은 읽지 않아도 돼요. (9장에서 배우는 '함수'로 만들었어요)

def check(label, actual, expected):
    if type(actual) == type(expected) and actual == expected:
        print(f'✅ {label}')
    else:
        print(f'❌ {label}  결과: {actual!r}  기대: {expected!r}')

check('parts', parts, ['2026', '11', '04'])
check('slash_date', slash_date, '2026/11/04')
check('compact', compact, '20261104')
check('second_word', second_word, '매일')
check('score_sum', score_sum, 177)
