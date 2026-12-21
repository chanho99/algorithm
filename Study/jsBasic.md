# JavaScript Basic
> JavaScript 기초 정리
<br>

## 배열 순회
각각 배열 값과 index 출력
```javascript
const arr = [1, 3, 5, 7, 9]

arr.forEach((e, i) => {
  console.log(e, i)
})

/*
1 0
3 1
5 2
7 3
9 4
*/
```
<br>

## 문자열 분해 & 조합
### .split()
- 문자열 분해
```javascript
const str = 'Hello world!';

const result = str.split(' ');
console.log(result)  // ['Hello', 'world!']
```

### .join()
- 문자열 조합
```javascript
const res = result.join(' ');
console.log(res)  // Hello world!
```
<br>

## 정렬
### .sort()
### 오름차순 정렬
```javascript
let numbers = [3, 8, 1, 6, 9, 7, 4, 2, 5]
numbers = numbers.sort((a, b) => a - b)
console.log(numbers)
```

### 내림차순 정렬
```javascript
// 1. -1을 곱하기
let numbers = [3, 8, 1, 6, 9, 7, 4, 2, 5]
numbers = numbers.sort((a, b) => (a - b) * -1)
console.log(numbers)

// 2. b - a
let numbers = [3, 8, 1, 6, 9, 7, 4, 2, 5]
numbers = numbers.sort((a, b) => b - a)
console.log(numbers)
```
<br>

✅ sort()의 기본 정렬은 문자열 기준
```javascript
[10, 9, 1, 2].sort()  // [1, 10, 2, 9]
[10, 9, 1, 2].sort((a, b) => a - b)  // [1, 2, 9, 10]
```
<br>

## 필터링
### .filter()
```javascript
const numbers = [1, 2, 3, 4, 5, 6]
const result = numbers.filter(e => e % 2 === 0)
console.log(result)  // [2, 4, 6]
```
<br>

## 배열 값 변경
### .map()
```javascript
const numbers = [1, 2, 3, 4, 5]
const result = numbers.map(e => e * 2)
console.log(result)  // [2, 4, 6, 8, 10]
```

### for문
```javascript
const numbers = [1, 2, 3, 4, 5]
let b = []
for (let e of numbers) {
  b.push(e * 2)
}
console.log(b)
```
<br>

## 누적해서 하나의 값 만들기
### reduce
```javascript
const numbers = [1, 2, 3, 4, 5]
const result = numbers.reduce((total, e) => total + e, 0)
console.log(result)  // 15
```
