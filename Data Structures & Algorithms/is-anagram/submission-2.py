class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        hashmap = {}
        for items in s:
            if items in hashmap:
                hashmap[items]+=1
            else:
                hashmap[items] =1

        for items in t:
            if items not in hashmap:
                return False
            if items in hashmap:
                hashmap[items]-=1

            if hashmap[items]<0:
                return False

            
        return True
        