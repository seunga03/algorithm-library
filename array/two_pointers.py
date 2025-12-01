def two_pointer_sum(arr, target):
    """
    정렬된 배열에서 두 포인터를 이용해 두 수의 합이 target이 되는 쌍 찾기
    - O(N)
    """
    left, right = 0, len(arr) - 1

    while left < right:
        s = arr[left] + arr[right]
        if s == target:
            return (left, right)
        elif s < target:
            left += 1
        else:
            right -= 1

    return None