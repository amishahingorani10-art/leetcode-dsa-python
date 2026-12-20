from typing import List
from collections import Counter
class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        if len(p)>len(s):
            return []
        p_count=Counter(p)
        window=Counter(s[:len(p)])
        result=[]
        if window==p_count:
            result.append(0)
        for right in range(len(p),len(s)):
            window[s[right]]+=1
            left_char=s[right-len(p)]
            window[left_char]-=1
            if window[left_char]==0:
                del window[left_char]
            if window==p_count:
                result.append(right-len(p)+1)
        return result