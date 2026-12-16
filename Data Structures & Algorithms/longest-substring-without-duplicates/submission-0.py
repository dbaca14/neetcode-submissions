class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = set()
        left = 0
        longest = 0

        for right in range(len(s)):
            # 1. Shrink from the left until the duplicate is gone
            while s[right] in window:
                window.remove(s[left])
                left += 1

            # 2. Expand: add the new character on the right
            window.add(s[right])

            # 3. Update the best length so far
            longest = max(longest, right - left + 1)

        return longest