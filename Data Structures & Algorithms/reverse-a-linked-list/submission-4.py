# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return head
        if not head.next:
            return head
        newHead = ListNode()
        def recurseLinkedList(head:ListNode) -> ListNode:
            nonlocal newHead
            if not head.next: #Base Case
                newHead = head #set return val
                return newHead
            prevNode = head
            nextNode = recurseLinkedList(head.next) # Recursion
            nextNode.next = prevNode
            nextNode = nextNode.next
            return nextNode        

        lastNode = recurseLinkedList(head)
        lastNode.next = None
        return newHead