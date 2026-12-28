class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        # Step 1: Check lengths
        if len(s) != len(t):
            return False

        # Step 2: Create an empty dictionary
        freq = {}

        # Step 3: Count characters in s
        for ch in s:
            if ch in freq:
                freq[ch] += 1
            else:
                freq[ch] = 1

        # Step 4: Decrease counts using t
        for ch in t:
            if ch not in freq:
                return False

            freq[ch] -= 1

            if freq[ch] < 0:
                return False

        # Step 5: All counts must be zero
        return True
