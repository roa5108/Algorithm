from collections import deque
import math

def solution(progresses, speeds):
    days=deque()
    answer = []
    
    for i in range(len(progresses)):
        day=math.ceil((100-progresses[i])/speeds[i])
        days.append(day)
    
    while days:
        start=days.popleft()
        cnt=1
        while days and days[0]<=start:
            days.popleft()
            cnt+=1
        answer.append(cnt)
        
    return answer