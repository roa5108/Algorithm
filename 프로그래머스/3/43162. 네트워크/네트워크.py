from collections import deque

def solution(n, computers):
    answer = 0
    visited=[False]*n

    def dfs(v):
        for i in range(n):
            if not visited[i] and computers[v][i]==1 and v!=i:
                visited[i]=True
                dfs(i)
                
    for j in range(n):
        if not visited[j]:
            dfs(j)
            answer+=1
    return answer