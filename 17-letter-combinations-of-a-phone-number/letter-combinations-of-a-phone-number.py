class Solution:
    def letterCombinations(self, digits):
        ans = []
        n = len(digits)

        mp = {
            2: ['a', 'b', 'c'],
            3: ['d', 'e', 'f'],
            4: ['g', 'h', 'i'],
            5: ['j', 'k', 'l'],
            6: ['m', 'n', 'o'],
            7: ['p', 'q', 'r', 's'],
            8: ['t', 'u', 'v'],
            9: ['w', 'x', 'y', 'z']
        }

        if n == 0:
            return ans

        if n == 1:
            d = int(digits[0])
            for ch in mp[d]:
                ans.append(ch)

        elif n == 2:
            d1 = int(digits[0])
            d2 = int(digits[1])

            for ch1 in mp[d1]:
                for ch2 in mp[d2]:
                    ans.append(ch1 + ch2)

        elif n == 3:
            d1 = int(digits[0])
            d2 = int(digits[1])
            d3 = int(digits[2])

            for ch1 in mp[d1]:
                for ch2 in mp[d2]:
                    for ch3 in mp[d3]:
                        ans.append(ch1 + ch2 + ch3)

        elif n == 4:
            d1 = int(digits[0])
            d2 = int(digits[1])
            d3 = int(digits[2])
            d4 = int(digits[3])

            for ch1 in mp[d1]:
                for ch2 in mp[d2]:
                    for ch3 in mp[d3]:
                        for ch4 in mp[d4]:
                            ans.append(ch1 + ch2 + ch3 + ch4)

        return ans