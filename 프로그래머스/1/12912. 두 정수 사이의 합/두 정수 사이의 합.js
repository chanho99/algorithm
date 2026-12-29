function solution(a, b) {
    const count = Math.abs(a - b) + 1;
    var sum = (a + b) * count / 2;
    return sum;
}