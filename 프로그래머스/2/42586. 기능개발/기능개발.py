from collections import deque
import math

def solution(progresses, speeds):
    answer = []
    q=deque([])
    
    for i in range(len(progresses)):
        diff = math.ceil((100-progresses[i])/speeds[i])
        q.append(diff)
    
    
    while q:
        cur=q.popleft()
        tmp=1
        while q and q[0]<=cur:
            q.popleft()
            tmp+=1
        else:
            answer.append(tmp)
            tmp=1
            
    return answer