class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        counts={}

        for char in nums:
            counts[char] = counts.get(char, 0) + 1

        for char, count in counts.items():
            if count >= 2:
                return True
        return False