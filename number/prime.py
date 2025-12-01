import math
from typing import List

def is_prime(n: int) -> bool:
    """
    정수 n이 소수인지 판별하는 함수
    - 2부터 √n까지만 탐색
    """
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True


def sieve(limit: int) -> List[int]:
    """
    에라토스테네스의 체를 이용해 limit 이하의 모든 소수를 반환
    - 시간 복잡도: O(N log log N)
    """
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False

    for i in range(2, int(math.sqrt(limit)) + 1):
        if sieve[i]:
            for j in range(i*i, limit + 1, i):
                sieve[j] = False

    return [i for i in range(limit + 1) if sieve[i]]


def prime_list_in_range(left: int, right: int) -> List[int]:
    """
    [left, right] 구간의 모든 소수 리스트 반환
    """
    primes = []
    for n in range(left, right + 1):
        if is_prime(n):
            primes.append(n)
    return primes