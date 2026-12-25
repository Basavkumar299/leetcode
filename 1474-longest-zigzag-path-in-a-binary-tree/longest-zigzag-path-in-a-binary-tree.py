# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
#right side view
class Queue:
    def __init__(self):
        self.stack1 = []
        self.stack2 = []
    def push(self, x):
        while len(self.stack1) > 0:
            self.stack2.append(self.stack1.pop())
        self.stack1.append(x)
        while len(self.stack2) > 0:
            self.stack1.append(self.stack2.pop())
    def pop(self):
        if len(self.stack1) == 0:
            return None
        return self.stack1.pop()

    def size(self):
        return len(self.stack1)
class Solution:
    def longestZigZag(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        max_len = 0
        queue = Queue()
        if root.left is not None:
            queue.push((root.left, False, 1))
        if root.right is not None:
            queue.push((root.right, True, 1))
        while queue.size() > 0:
            node, go_left, steps = queue.pop()
            max_len = max(max_len, steps)
            if go_left:
                if node.left is not None:
                    queue.push((node.left, False, steps + 1))
                if node.right is not None:
                    queue.push((node.right, True, 1))
            else:
                if node.right is not None:
                    queue.push((node.right, True, steps + 1))
                if node.left is not None:
                    queue.push((node.left, False, 1))
        return max_len
