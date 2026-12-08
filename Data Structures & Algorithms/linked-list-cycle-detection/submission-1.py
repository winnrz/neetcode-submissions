# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        p = head
        seen = {}

        while p is not None:
            if p in seen:
                return True

            seen[p] = p.next
            p = p.next
        
        return False
            

        

        