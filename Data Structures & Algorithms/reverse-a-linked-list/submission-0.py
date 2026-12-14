# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        cur_node = head
        while cur_node:
            # save cur node 
            prev_cur = cur_node.next
            # cur node point to previous
            cur_node.next = prev
            # update so cur_node can always point to prev
            prev = cur_node
            # update cur node pointer
            cur_node = prev_cur
        return prev