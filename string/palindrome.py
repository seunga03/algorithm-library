def is_palindrome(s: str) -> bool:
    """
    문자열이 회문인지 판별
    """
    return s == s[::-1]
