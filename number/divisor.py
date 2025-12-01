import math
from typing import List, Dict

def count_divisors(n: int) -> int:
    """
    정수 n의 약수 개수 구하기
    - 1부터 √n까지만 탐색하여 시간 복잡도를 O(√N)으로 최적화
    """
    count = 0
    for i in range(1, int(math.sqrt(n)) + 1):
        if n % i == 0:
            if i * i == n:
                count += 1      # 완전제곱수인 경우 중복 방지
            else:
                count += 2
    return count


def list_divisors(n: int) -> List[int]:
    """
    정수 n의 모든 약수를 오름차순 리스트로 반환하는 함수
    """
    small = []
    large = []
    for i in range(1, int(math.sqrt(n)) + 1):
        if n % i == 0:
            small.append(i)
            if i * i != n:
                large.append(n // i)
    return small + large[::-1]


def sum_of_divisors(n: int) -> int:
    """
    정수 n의 모든 약수의 합 구하기
    """
    total = 0
    for i in range(1, int(math.sqrt(n)) + 1):
        if n % i == 0:
            total += i
            if i * i != n:
                total += n // i
    return total


def prime_factorization(n: int) -> Dict[int, int]:
    """
    정수 n의 소인수분해 결과를 {소수: 지수} 형태로 반환
    """
    factors = {}
    temp = n

    while temp % 2 == 0:
        factors[2] = factors.get(2, 0) + 1
        temp //= 2

    for i in range(3, int(math.sqrt(temp)) + 1, 2):
        while temp % i == 0:
            factors[i] = factors.get(i, 0) + 1
            temp //= i

    if temp > 1:
        factors[temp] = 1

    return factors


def count_from_factorization(factors: Dict[int, int]) -> int:
    """
    소인수분해 결과를 이용해서 약수 개수 구하기
    - 공식: (a1 + 1)(a2 + 1)(...)
    """
    result = 1
    for exp in factors.values():
        result *= (exp + 1)
    return result