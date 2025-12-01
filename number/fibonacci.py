def fibonacci_dp(n: int) -> int:
    """
    DP(바텀업)를 이용한 피보나치 수열 계산
    - 시간 복잡도: O(N)
    """
    if n <= 1:
        return n

    dp = [0] * (n + 1)
    dp[1] = 1

    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]

    return dp[n]


def fibonacci_recursive(n: int) -> int:
    """
    재귀 방식 피보나치 (비효율적, 교육 목적)
    - 시간 복잡도: O(2^N)
    """
    if n <= 1:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)