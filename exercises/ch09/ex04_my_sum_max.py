# 9장 문제 4: sum과 max 직접 만들기
#
# 할 일: 함수마다 `pass  # TODO` 줄을 지우고, 결과를 return으로 돌려주는 코드를 쓰세요.
#        print로 출력만 하면 채점되지 않아요. 꼭 return으로 돌려줘야 해요.
# 읽는 법: `함수(값) → 결과`는 "그 값을 넣어 함수를 부르면 결과를 돌려줘야 한다"는 뜻이에요.
#
# 파이썬에 있는 sum(), max()를 쓰지 말고, 반복문으로 직접 만들어 보세요.
#
# 채점: python3 exercises/ch09/ex04_my_sum_max.py
# 힌트: 강의 7장 "패턴 1: 합계 구하기", "패턴 3: 가장 큰 값 찾기"
#       음수만 있는 리스트도 있어요! 최댓값은 0이 아니라 첫 번째 값으로 시작하세요.


# (1) 리스트의 합을 돌려주세요. 빈 리스트면 0이에요.
#     my_sum([1, 2, 3]) → 6
def my_sum(nums):
    total = 0
    for i in nums:
        total += i
    return total    
    


# (2) 리스트에서 가장 큰 값을 돌려주세요. 리스트는 비어 있지 않아요.
#     my_max([3, 9, 2]) → 9
def my_max(nums):
    max = nums[0]
    for i in nums:
        if i > max:
            max = i
    return max        

# (3) 리스트의 평균을 돌려주세요. 위에서 만든 my_sum을 써 보세요.
#     my_average([1, 2, 3, 4]) → 2.5
def my_average(nums):
    return my_sum(nums) / len(nums)

# ───── 채점 코드 ─────
# 9장까지 배웠다면 이제 읽을 수 있어요! (try/except는 에러가 나도 멈추지 않게 하는 문법이에요)

def check(func, args, expected):
    call = f"{func.__name__}({', '.join(repr(a) for a in args)})"
    try:
        actual = func(*args)
    except Exception as e:
        print(f'❌ {call}  에러: {type(e).__name__}: {e}')
        return
    if type(actual) == type(expected) and actual == expected:
        print(f'✅ {call}')
    else:
        print(f'❌ {call}  결과: {actual!r}  기대: {expected!r}')

check(my_sum, ([1, 2, 3],), 6)
check(my_sum, ([],), 0)
check(my_sum, ([-5, 5, 10],), 10)
check(my_max, ([3, 9, 2],), 9)
check(my_max, ([7],), 7)
check(my_max, ([-5, -2, -9],), -2)
check(my_average, ([1, 2, 3, 4],), 2.5)
check(my_average, ([10, 20],), 15.0)
