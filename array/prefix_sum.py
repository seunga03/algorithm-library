def prefix_sum(arr):
    """
    배열의 prefix sum(누적합) 배열 생성
    """
    ps = [0] * (len(arr) + 1)
    for i in range(len(arr)):
        ps[i + 1] = ps[i] + arr[i]
    return ps


def range_sum(ps, left, right):
    """
    누적합 기반 구간합 구하기
    - ps: prefix sum 배열
    - [left, right] 구간의 합
    """
    return ps[right + 1] - ps[left]
