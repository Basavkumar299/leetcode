class Solution:
    def successfulPairs(self, spells: list[int], potions: list[int], success: int) -> list[int]:
        potions.sort()
        m = len(potions)
        result = []
        for spell in spells:
            min_potion = (success + spell - 1) // spell
            left, right = 0, m - 1
            idx = m
            while left <= right:
                mid = left + (right - left) // 2
                if potions[mid] >= min_potion:
                    idx = mid
                    right = mid - 1
                else:
                    left = mid + 1
            result.append(m - idx)
        return result
