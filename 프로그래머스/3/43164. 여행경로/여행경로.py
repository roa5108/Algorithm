def solution(tickets):
    used=[False]*len(tickets)
    path=["ICN"]
    tickets.sort()
    
    def dfs(airport, path):
        for i, (s,e) in enumerate(tickets):
            if not used[i] and airport==s:
                used[i]=True
                path.append(e)
                dfs(e,path)
                if len(path)==len(tickets)+1:
                    return True
                else:
                    path.pop()
                    used[i]=False
                    dfs(e,path)
        
    dfs("ICN",path)
    return path