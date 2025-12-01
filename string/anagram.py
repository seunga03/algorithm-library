from collections import Counter

def is_anagram(a: str, b: str) -> bool:
    """
    두 문자열이 애너그램 관계인지 판별
    """
    return Counter(a) == Counter(b)