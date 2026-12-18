class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        bulls, cows = 0, 0
        counter = [0] * 10

        for i in range(len(secret)):

            if secret[i] == guess[i]:
                bulls += 1
            
            else:
                if counter[int(secret[i])] < 0:
                    cows += 1
                if counter[int(guess[i])] > 0:
                    cows += 1
                
                counter[int(secret[i])] += 1
                counter[int(guess[i])] -= 1

        return f"{bulls}A{cows}B"