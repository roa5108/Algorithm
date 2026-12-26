from collections import deque

def solution(maps):
    answer = 0
    dr=[-1,1,0,0]
    dc=[0,0,-1,1]
    n=len(maps)
    m=len(maps[0])
    
    def bfs(start,end):
        q=deque([(start,end)])
        while q:
            cur=q.popleft()
            r,c=cur[0],cur[1]
            for i in range(4):
                nr=r+dr[i]
                nc=c+dc[i]
                if 0<=nr<n and 0<=nc<m and maps[nr][nc]==1:
                    maps[nr][nc]=maps[r][c]+1
                    q.append((nr,nc))
        
    bfs(0,0)
    return maps[n-1][m-1] if maps[n-1][m-1]>1 else -1