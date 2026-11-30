class Solution:
    def countPrimes(self, n: int) -> int:
        count = 0
        is_prime = [True]*(n+1)

        for i in range(2,n):
            if is_prime[i]:
                count+=1

                for j in range(i*2,n,i):
                    is_prime[j] = False
        return count