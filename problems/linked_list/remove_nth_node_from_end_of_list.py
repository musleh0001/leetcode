from __future__ import annotations

from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next: Optional[ListNode] = None):
        self.val = val
        self.next = next


class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        """
        Given the head of a linked list, 
        remove the nth node from the end of the list and return its head.
        """
        
        dummy = ListNode(0, head)
        fast = dummy 
        slow = dummy

        for _ in range(n + 1): # type: ignore
            fast = fast.next # type: ignore
        
        while fast:
            fast = fast.next 
            slow = slow.next
        
        slow.next = slow.next.next # type: ignore
        return dummy.next
