def max_sum_subarray(arr, k):
    """
    크기 k의 연속 부분 배열의 최대 합 구하기
    - 슬라이딩 윈도우 기법
    - O(N)
    """
    window_sum = sum(arr[:k])
    max_sum = window_sum

    for i in range(k, len(arr)):
        window_sum += arr[i] - arr[i - k]
        max_sum = max(max_sum, window_sum)

    return max_sum