function solution(arr, divisor) {
    arr.sort((a, b) => a - b);
    const result = [];
    for (const n of arr) {
        if (n % divisor === 0) {
            result.push(n);
        }
    }
    if (result.length === 0) {
        return [-1];
    }
    return result;
}