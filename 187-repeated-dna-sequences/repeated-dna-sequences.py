class Solution(object):
    def findRepeatedDnaSequences(self, s):
        seen, repeat = set(), set()

        for l in range(len(s) - 9):
            cur = s[l : l + 10]
            if cur in seen:
                repeat.add(cur)
            seen.add(cur)

        return list(repeat)