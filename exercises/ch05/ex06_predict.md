# 5장 문제 6: 결과 예측하기

입력과 코드를 보고 결과를 먼저 적어 보세요. 그다음 `input.txt`에 입력을 적고 `python3 파일.py < input.txt`로 확인하세요.

## 1번

입력:
```
4
```
```python
n = input()
print(n * 3)
```

내 예측:444

## 2번

입력:
```
4
```
```python
n = int(input())
print(n * 3)
```

내 예측:12

## 3번

입력:
```
10 20
```
```python
a, b = input().split()
print(a + b)
```

내 예측:1020

## 4번

입력:
```
10 20
```
```python
a, b = map(int, input().split())
print(b // a, b % a)
```

내 예측:2 0

## 5번

입력:
```
7
```
```python
x = float(input())
print(x / 2)
```

내 예측:3.5

## 6번

입력:
```
1 2 3
```
```python
a, b = map(int, input().split())
print(a + b)
```

내 예측 (결과일까요, 에러일까요?):3개를 입력해서 애러

---

틀린 문제가 있으면 **왜 틀렸는지 한 줄로** 적어 두세요.
