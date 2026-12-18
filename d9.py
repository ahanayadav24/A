# d9 Dynamic Programming: Fibonacci Series
def fibonacci(n):
    dp = [0, 1]
    for i in range(2, n + 1):
        dp.append(dp[i - 1] + dp[i - 2])
    return dp

fib = fibonacci(10)
print("Fibonacci series:", *fib)
print("F(10) =", fib[10])
