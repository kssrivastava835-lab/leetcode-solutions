class Solution(object):
    def copyRandomList(self, head):

        if not head:
            return None

        mapping = {}

        # Step 1: Create all copied nodes
        curr = head

        while curr:
            mapping[curr] = Node(curr.val)
            curr = curr.next

        # Step 2: Connect next and random pointers
        curr = head

        while curr:
            copy_node = mapping[curr]

            copy_node.next = mapping.get(curr.next)
            copy_node.random = mapping.get(curr.random)

            curr = curr.next

        return mapping[head]