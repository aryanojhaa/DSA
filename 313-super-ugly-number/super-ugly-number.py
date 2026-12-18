class Solution:
    def nthSuperUglyNumber(self, n: int, primes: List[int]) -> int:
        superUglyNumbers = [1] * n
        primePointerIndices = [0] * len(primes)
        nextMultipleForPrime = primes[:]
        for i in range(1, n):
            minNextUglyNumber = min(nextMultipleForPrime)
            superUglyNumbers[i] = minNextUglyNumber
            for j in range(len(primes)):
                if nextMultipleForPrime[j] == minNextUglyNumber:
                    primePointerIndices[j] += 1
                    nextMultipleForPrime[j] = superUglyNumbers[primePointerIndices[j]] * primes[j]
        return superUglyNumbers[-1]