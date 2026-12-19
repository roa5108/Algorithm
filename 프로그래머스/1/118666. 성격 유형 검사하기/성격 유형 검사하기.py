def solution(survey, choices):
    scores = {
        'R':0, 'T':0,
        'C':0, 'F':0,
        'J':0, 'M':0,
        'A':0, 'N':0
    }
    
    for (disagree, agree), choice in zip(survey, choices):
        if choice < 4:
            scores[disagree] += 4-choice
        elif choice > 4:
            scores[agree] += choice-4
    
    indicators = [('R','T'), ('C', 'F'), ('J', 'M'), ('A', 'N')]
    return ''.join(a if scores[a]>=scores[b] else b for a,b in indicators)