def is_square(n: int) -> bool:
    """
    n이 완전제곱수인지 판별
    """
    root = int(n**0.5)
    return root * root == n


def is_even(n: int) -> bool:
    """짝수 여부 확인"""
    return n % 2 == 0


def is_odd(n: int) -> bool:
    """홀수 여부 확인"""
    return n % 2 == 0