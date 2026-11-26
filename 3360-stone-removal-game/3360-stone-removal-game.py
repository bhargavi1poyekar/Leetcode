class Solution:
    def canAliceWin(self, n: int) -> bool:
        
        stone_remove = 10
        if n < stone_remove: 
            return False

        is_Alice = 1 
        while stone_remove <= n:
            n -= stone_remove
            stone_remove -= 1
            is_Alice ^= 1
        
        return not bool(is_Alice)
        

