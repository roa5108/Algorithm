from collections import deque

def solution(n, m, v, edges):
    answer = []
    graph=[[] for _ in range(n+1)]
    visited=[False]*(n+1)
    
    for edge in edges:
        a,b=edge[0],edge[1]
        graph[a].append(b)
        graph[b].append(a)

    for k in graph:
        k.sort()
    
    arr=[]
    def dfs(v,visited):
        visited[v]=True
        arr.append(v)
        for i in graph[v]:
            if not visited[i]:
                visited[i]=True
                dfs(i,visited)
                

    def bfs(v,visited):
        q=deque([v])
        visited[v]=True
        arr2=[]
        
        while q:
            cur=q.popleft()
            arr2.append(cur)
            for i in graph[cur]:
                if not visited[i]:
                    visited[i]=True
                    q.append(i)
        return arr2

    dfs(v,visited)
    answer.append(arr)
    visited=[False]*(n+1)
    answer.append(bfs(v,visited))
    
    return answer


# ---- 입출력 코드 ----
import sys as __cib_sys


def __cib_main():
    if 'solution' not in globals():
        raise NameError('__cib_nosolution')
    __cib_t = __cib_sys.stdin.buffer.read().split()
    __cib_n = len(__cib_t)
    __cib_P = [0]

    def __cib_tok():
        p = __cib_P[0]
        if p >= __cib_n:
            raise EOFError
        __cib_P[0] = p + 1
        return __cib_t[p]

    def __cib_many(n, f):
        p = __cib_P[0]
        if n < 0 or p + n > __cib_n:
            raise EOFError
        __cib_P[0] = p + n
        return list(map(f, __cib_t[p:p + n]))

    def __cib_more():
        return __cib_P[0] < __cib_n

    __cib_has = __cib_more

    def __cib_s(b):
        return b.decode()

    def __cib_f(r):
        return '\n'.join(" ".join(map(str, row)) for row in r)

    __cib_o = []
    try:
        __cib_v0 = int(__cib_tok())
        __cib_v1 = int(__cib_tok())
        __cib_v2 = int(__cib_tok())
        __cib_v3 = [__cib_many(2, int) for _ in range(__cib_v1)]
    except Exception:
        raise RuntimeError('__cib_input') from None
    __cib_o.append(__cib_f(solution(__cib_v0, __cib_v1, __cib_v2, __cib_v3)))
    if __cib_o:
        __cib_sys.stdout.write('\n'.join(__cib_o) + '\n')


__cib_main()
