def solution(tickets):
    used=[False]*len(tickets)
    tickets.sort()
    path=["ICN"]
    
    def dfs(airport, path):
        for i , (start, end) in enumerate(tickets):
            if not used[i] and airport==start:
                used[i]=True
                path.append(end)
                dfs(end, path)
                if len(path)==len(tickets)+1:
                    return True
                else:
                    path.pop()
                    used[i]=False
                    dfs(end, path)
    dfs("ICN",path)
    return path