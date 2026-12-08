from collections import deque
from typing import Optional

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        
        p_queue = deque([p])
        q_queue = deque([q])

        while p_queue and q_queue:
            p_node = p_queue.popleft()
            q_node = q_queue.popleft()

            if p_node is None and q_node is None:
                continue

            if p_node is None or q_node is None:
                return False

            if p_node.val != q_node.val:
                return False
            
            p_queue.append(p_node.left)
            q_queue.append(q_node.left)

            p_queue.append(p_node.right)
            q_queue.append(q_node.right)
        
        return True