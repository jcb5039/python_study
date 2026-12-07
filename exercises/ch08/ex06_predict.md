# 8장 문제 6: 결과 예측하기

코드를 **실행하지 말고** 결과를 먼저 적어 보세요. 그다음 직접 실행해서 확인하세요.

## 1번

```python
a = [10, 20, 30, 40]
print(a[1], a[-1], a[1:3])
```

내 예측:20 40 [20,30]

## 2번

```python
a = [3, 1, 2]
b = sorted(a)
print(a, b)
```

내 예측:[3, 1, 2] [1, 2, 3]

## 3번

```python
a = [3, 1, 2]
a.sort()
print(a)
```

내 예측:[1, 2, 3]

## 4번

```python
a = [3, 1, 2]
a = a.sort()
print(a)
```

내 예측:none

## 5번

```python
a = []
for i in range(5):
    if i % 2 == 1:
        a.append(i * 10)
print(a, len(a))
```

내 예측:[10, 30], 2

## 6번

```python
a = [1, 2, 3]
a.append([4, 5])
print(len(a))
```

내 예측 (힌트: 리스트 안에 리스트가 통째로 한 칸에 들어갈 수 있어요):4

## 7번

```python
a = [5, 3, 5, 1]
a.remove(5)
print(a, a.count(5))
```

내 예측:[3, 5, 1] 1

## 8번

```python
nums = [4, 8, 6]
print(sum(nums) // len(nums), max(nums) - min(nums))
```

내 예측:6 4

---

틀린 문제가 있으면 **왜 틀렸는지 한 줄로** 적어 두세요.
