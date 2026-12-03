def to_sec(t):
    m, s = map(int, t.split(':'))
    return m * 60 + s

def op_skip(pos, start, end):
    if start <= pos <= end:
        pos = end
    return pos

def solution(video_len, pos, op_start, op_end, commands):
    video_len = to_sec(video_len)
    pos = to_sec(pos)
    op_start = to_sec(op_start)
    op_end = to_sec(op_end)
    
    pos = op_skip(pos, op_start, op_end)
    
    for c in commands:
        if c == "prev":
            pos -= 10
        elif c == "next":
            pos += 10
        
        if pos < 0:
            pos = 0
        elif pos > video_len:
            pos = video_len
            
        pos = op_skip(pos, op_start, op_end)
    
    answer = f"{pos//60:02d}:{pos%60:02d}"
    return answer