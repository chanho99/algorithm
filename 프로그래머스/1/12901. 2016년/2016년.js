function solution(a, b) {
    const days = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30];
    const week = ['THU', 'FRI', 'SAT', 'SUN', 'MON', 'TUE', 'WED'];
    
    let total = b;
    for (let i = 0; i < a-1; i++) {
        total += days[i];
    }
    
    return week[total % 7];
}