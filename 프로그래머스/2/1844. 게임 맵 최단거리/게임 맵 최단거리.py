from collections import deque

def solution(maps):
    dr=[-1,1,0,0]
    dc=[0,0,-1,1]
    n,m=len(maps), len(maps[0])
    
    def bfs(i,j):
        q=deque([(i,j)])
        
        while q:
            r,c=q.popleft()
            for k in range(4):
                nr, nc = r+dr[k], c+dc[k]
                if 0<=nr<n and 0<=nc<m and maps[nr][nc]==1:
                    q.append((nr,nc))
                    maps[nr][nc]=maps[r][c]+1

    bfs(0,0)
    if maps[n-1][m-1]==1:
        return -1
    else:
        return maps[n-1][m-1]