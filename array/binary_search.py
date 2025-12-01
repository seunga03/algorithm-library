def binary_search(arr, target):
    """
    정렬된 배열(arr)에서 이분 탐색으로 target의 존재 여부를 찾는 함수
    - O(log N)
    """
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1
