from collections import Counter

def solution(topping):
    left=set()
    right=Counter(topping)
    cnt=0
    
    for t in topping[:-1]:
        left.add(t)
        right[t]-=1
        if right[t]==0:
            del right[t]
        if len(left)==len(right):
            cnt+=1
        
    return cnt