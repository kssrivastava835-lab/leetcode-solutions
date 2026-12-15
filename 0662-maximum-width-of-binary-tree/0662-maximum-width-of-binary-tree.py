from collections import deque
# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def widthOfBinaryTree(self, root):
        queue = deque([(root,0)])
        max_width = 0
        while queue:
            level_size = len(queue)
            first = queue[0][1]
            last = queue[-1][1]
            max_width = max(max_width,last - first + 1)
            for _ in range(level_size):
                node, index = queue.popleft()
                if node.left:
                    queue.append((node.left, 2 * index + 1))

                if node.right:
                    queue.append((node.right,2* index + 2))

        return max_width

