def char_frequency(s: str):
    """
    문자열 내 문자 빈도수 딕셔너리로 반환
    """
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    return freq
