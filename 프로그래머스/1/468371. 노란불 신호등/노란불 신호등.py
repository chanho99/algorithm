import math

def solution(signals):
    signals_lcm = 1
    for g, y, r in signals:
        signals_lcm = math.lcm(signals_lcm, g + y + r)
        
    for i in range(1, signals_lcm + 1):
        count = 0
        for g, y, r in signals:
            t = (i-1) % (g+y+r)
            if g <= t < g+y:
                count += 1
            else:
                break
        if count == len(signals):
            return i
    return -1