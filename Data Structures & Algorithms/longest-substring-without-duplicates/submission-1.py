class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        win = set()
        win_size = 0
        l = 0

        for r in range(len(s)):
            
            while s[r] in win:
                win.remove(s[l])
                l += 1
            win.add(s[r])
            win_size = max(win_size, r - l + 1)
        
        return win_size