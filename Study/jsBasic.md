# JavaScript Basic
> JavaScript 기초 정리
<br>

## 1. 배열 순회
### forEach
- 각각 배열 값과 index 출력
- 중간에 break로 빠져나올 수 없음
```javascript
const arr = [1, 3, 5, 7, 9]

arr.forEach((e, i) => {
  console.log(e, i)
})

/*
1 0
3 1
5 2
...
*/
```

### for / for...of
- break 사용 가능
```javascript
// index
for (let i = 0; i < arr.length; i++) {
  console.log(arr[i])
}

// 값
for (const e of arr) {
  console.log(e)
}
```
✅ for...in은 배열에 쓰면 값이 아니라 index(문자열)가 나옴

<br>

## 2. 형태 변환
### split
- 문자열 → 배열
```javascript
const str = 'Hello world!';

const result = str.split(' ');
console.log(result)  // ['Hello', 'world!']
```

### join
- 배열 → 문자열
```javascript
const res = result.join(' ');
console.log(res)  // Hello world!
```

### Number
- 문자열 → 숫자
```javascript
Number('123')  // 123
Number('12a')  // NaN
```

### String
- 숫자 → 문자열
```javascript
String(123)  // '123'
```
<br>

## 3. 배열 가공
### map
- 값 변경
```javascript
// map
const numbers = [1, 2, 3, 4, 5]
const result = numbers.map(e => e * 2)
console.log(result)  // [2, 4, 6, 8, 10]

// for문
const numbers = [1, 2, 3, 4, 5]
let b = []
for (let e of numbers) {
  b.push(e * 2)
}
console.log(b)
```

### filter
- 필터링
```javascript
const numbers = [1, 2, 3, 4, 5, 6]
const result = numbers.filter(e => e % 2 === 0)
console.log(result)  // [2, 4, 6]
```

### slice
- 배열이나 문자열 일부를 잘라서 새로 만들기
```javascript
배열.slice(시작, 끝)  // 시작은 포함, 끝은 미포함

const arr = [10, 20, 30, 40, 50];

arr.slice(1, 3)  // [20, 30]
arr.slice(2)  // [30, 40, 50]
arr.slice(-2)  // [40, 50]
arr.slice()  // 전체 복사
arr.slice(0, 0)  // []

'hello'.slice(1, 3)  // 'el'
```

### reduce
- 누적해서 하나의 값 만들기
```javascript
배열.reduce((누적값, 현재값) => 다음 누적값, 초기값)

const numbers = [1, 2, 3, 4, 5]
numbers.reduce((acc, e) => acc + e, 0)  // 15
numbers.reduce((acc, e) => acc + e, 10)  // 25
numbers.reduce((acc, e) => Math.max(acc, e))  // 5

[].reduce((acc, e) => acc + e, 0)  // 0
[].reduce((acc, e) => acc + e)  // TypeError
```
<br>

## 4. 정렬
### sort
- 원본이 바뀜 (유지하려면 `[...numbers].sort()`)
```javascript
// 오름차순 정렬
numbers.sort((a, b) => a - b)
console.log(numbers)

// 내림차순 정렬
numbers.sort((a, b) => b - a)
console.log(numbers)
```

✅ sort()의 기본 정렬은 문자열 기준
```javascript
[10, 9, 1, 2].sort()  // [1, 10, 2, 9]
[10, 9, 1, 2].sort((a, b) => a - b)  // [1, 2, 9, 10]
```

### 문자열 정렬
```javascript
const arr = ['banana', 'apple', 'cherry']

arr.sort()  // 사전 순
arr.sort((a, b) => a.localeCompare(b))  // 사전 순
arr.sort((a, b) => b.localeCompare(a))  // 사전 역순
arr.sort((a, b) => a.length - b.length)  // 길이 순

// n번째 글자 순, 같으면 사전 순
strings.sort((a, b) => {
  if (a[n] === b[n]) return a.localeCompare(b)
  return a[n].localeCompare(b[n])
})
```
<br>

## 5. 문자열 메서드
```javascript
'abc'.repeat(3)  // 'abcabcabc'
'Hello'.toUpperCase  // 'HELLO'
'Hello'.toLowerCase  // 'hello'
```
<br>

## 6. 자주 쓰는 Math 함수
```javascript
Math.abs(x)  // 절댓값
Math.max(a, b)  // 최댓값
Math.min(a, b)  // 최솟값
Math.floor(x)  // 내림
Math.ceil(x)  // 올림
Math.round(x)  // 반올림
Math.sqrt(x)  // 제곱근
Math.pow(a, b)  // 거듭제곱
```
