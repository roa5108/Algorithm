import math


def solution(n):
    arr = []

    def sosu(k):
        if k < 2:
            return False
        for i in range(2, (int(k**0.5)) + 1):
            if k % i == 0:
                return False
        return True

    for i in range(2, n + 1):
        if sosu(i):
            arr.append(i)

    answer = 0
    left = 0
    right = 0
    curr = 0

    while True:
        if curr >= n:
            if curr == n:
                answer += 1
            curr -= arr[left]
            left += 1
        else:
            if right == len(arr):
                break
            curr += arr[right]
            right += 1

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
