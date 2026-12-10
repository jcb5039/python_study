# 8장 문제 7: 결과 예측하기 2

코드를 **실행하지 말고** 결과를 먼저 적어 보세요. 그다음 직접 실행해서 확인하세요.

## 1번

```python
a = [5, 10, 15, 20, 25]
print(a[:2], a[2:], a[-2:])
```

내 예측:[5, 10] [15, 20, 25] [20, 25]

## 2번

```python
a = [4, 2, 9, 1]
b = sorted(a, reverse=True)
a.sort()
print(a, b)
```

내 예측:[1, 2, 4, 9] [9, 4, 2, 1]

## 3번

```python
a = [3, 2, 1]
b = a.sort()
print(a, b)
```

내 예측:[3, 2, 1] None

## 4번

```python
a = []
for i in range(1, 10):
    if i % 3 == 0:
        a.append(i + 1)
print(a, len(a))
```

내 예측:[4, 7, 10] 3

## 5번

```python
a = [10, 20]
a.append([30, 40])
a.append(50)
print(len(a), a[2])
```

내 예측:4 [30, 40]

## 6번

```python
a = [2, 7, 2, 7, 2]
a.remove(2)
a.remove(7)
print(a, a.count(2))
```

내 예측:[2, 7, 2] 2

## 7번

```python
a = [1, 2, 3]
a.insert(1, 9)
x = a.pop()
print(x, a)
```

내 예측:3 [1, 9, 2, 3]

## 8번

```python
nums = [7, 3, 9, 5]
print(max(nums) + min(nums), sum(nums) // len(nums), nums.index(max(nums)))
```

내 예측:12 6 2

## 9번

```python
a = [3, 1, 2]
print(a)
print(*a)
print('-'.join(map(str, a)))
```

내 예측 (세 줄로 적어 보세요):[3, 1, 2] 3 1 2 3-1-2

---

틀린 문제가 있으면 **왜 틀렸는지 한 줄로** 적어 두세요.
