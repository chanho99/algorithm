# JavaScript Algorithm
> JavaScript 알고리즘 정리
<br>

## DFS (Depth First Search)
```javascript
const dfs(here, visited = new Set() => {
  if (visited.has(here)) return
  visited.add(here)
  console.log(here)
  graph[here].forEach(e => dfs(e, visited)
}

dfs(1);
```
<br>

## 이분탐색
```javascript
const numbers = [1, 2, 3, 4, ..., 100]

const bfs = () => {
  let start = 0;
  let end = numbers.length - 1;
  const target = 55;

  while (start <= end) {
    let mid = Math.floor((start + end) / 2)
    if (numbers[mid] == target) {
      console.log('{mid}번째 발견')
    }
    else if (numbers[mid] > target) {
      end = mid - 1
    }
    else {
    start = mid + 1
    }
  }
  return -1;
}

const answer = bfs()
console.log(answer)
```
<br>

## DP (Dynamic Programming)
- 피보나치
```javascript
const fibonacci = (idx, memo = {}) => {
  if (idx <= 2) return 1;
  if (idx in memo) return memo[idx]
  memo[idx] = fibonacci(idx - 1, memo) + fibonacci(idx - 2, memo)
  return memo[idx]
}

const result = fibonacci(11)
console.log(result)
```
