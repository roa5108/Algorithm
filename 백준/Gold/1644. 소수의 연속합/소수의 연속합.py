def solution(n):
    is_prime=[True]*(n+1)
    is_prime[0]=is_prime[1]=False

    for i in range(2, int(n**0.5)+1):
        if is_prime[i]:
            for j in range(i*i, n+1, i):
                is_prime[j]=False
    primes=[i for i, ok in enumerate(is_prime) if ok]

    prefix=[0]
    for p in primes:
        prefix.append(prefix[-1]+p)

    answer = 0
    left, right=0,1
    m=len(prefix)
    
    while right<m:
        diff=prefix[right]-prefix[left]
        if diff==n:
            answer+=1
            right+=1
            left+=1
        elif diff<n:
            right+=1
        else:
            left+=1
            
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
        return str(r)

    __cib_o = []
    try:
        __cib_v0 = int(__cib_tok())
    except Exception:
        raise RuntimeError('__cib_input') from None
    __cib_o.append(__cib_f(solution(__cib_v0)))
    if __cib_o:
        __cib_sys.stdout.write('\n'.join(__cib_o) + '\n')


__cib_main()
