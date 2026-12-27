# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        # init vars
        if left == right:
            return head
        before = after = start = None
        # iterate thru list to reach left
        i = 1
        curr = head
        while curr:
        # store ptr before left
            if i == left-1:
                before = curr
            elif i == left:
                start = curr
            elif i == right:
                after = curr.next
            curr = curr.next
            i +=1
        # reverse left to right
        prev = start
        curr = start.next
        while curr:
            if curr == after:
                break
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next
        # store ptr after right
        # set before next to reversed head
        if before: 
            before.next = prev
        # set reversed tail next to after
        start.next = after
        # return updated head
        return head if before else prev