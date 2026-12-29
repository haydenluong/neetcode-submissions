# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        curr = head 
        dummy = head 
        i = 1 

        while dummy.next: 
            i += 1
            dummy = dummy.next 
        
        half = (i) // 2 
        for _ in range(half):
            curr = curr.next 
        second = curr.next 
        curr.next = None


        # reverse the linked list 
        prev = None
        while second: 
            nxt = second.next 
            second.next = prev
            prev = second
            second = nxt


        # merge the two list 
        first, second = head, prev
        while second: 
            tmp1 = first.next 
            tmp2 = second.next 

            first.next = second
            second.next = tmp1 

            first = tmp1 
            second = tmp2         