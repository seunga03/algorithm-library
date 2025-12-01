def find_substring(s: str, pattern: str) -> int:
    """
    문자열 s에서 pattern이 처음 등장하는 인덱스를 반환
    - Python의 find()를 모방
    """
    for i in range(len(s) - len(pattern) + 1):
        if s[i:i+len(pattern)] == pattern:
            return i
    return -1
