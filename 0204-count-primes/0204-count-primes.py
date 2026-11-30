class Solution:
    def countPrimes(self, n: int) -> int:
        count = 0
        isprime = [True]*(n+1)
        
        for i in range(2,n):
            if isprime[i]:
                count +=1

                for j in range(i*2,n,i):
                    isprime[j] = False

        return count
        