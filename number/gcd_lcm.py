def gcd(a: int, b: int) -> int:
    """
    유클리드 호제법을 이용한 최대공약수(GCD) 계산
    """
    while b != 0:
        a, b = b, a % b
    return a


def lcm(a: int, b: int) -> int:
    """
    최소공배수(LCM) 계산
    - 공식: lcm(a, b) = a * b // gcd(a, b)
    """
    return a * b // gcd(a, b)