def solution(spell, dic):
    for dicWord in dic:
        tmp=0
        for s in spell:
            if s in dicWord:
                tmp+=1
        if tmp==len(spell):
            return 1
        else:
            continue

    return 2
