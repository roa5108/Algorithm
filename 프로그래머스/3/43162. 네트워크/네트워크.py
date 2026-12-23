def solution(n, computers):
    visited=[False]*n
    cnt=0
    
    def dfs(v):
        for i in range(n):
            if not visited[i] and v!=i and computers[v][i]==1:
                visited[i]=True
                dfs(i)
                
    for j in range(n):
        if not visited[j]:
            dfs(j)
            cnt+=1
        
    return cnt