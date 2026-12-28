# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        '''
        Null<-p m->n->?
        1. Null<-p<-m n->?
        2. Null<-x<-p=m n->?
        3. Null<-x<-p m=n->?
        4. Null<-x<-p m->n->?
        Loop if n'''
        if not head:
            return head
        if not head.next:
            return head
        prevNode = head
        midNode = head.next
        nextNode = midNode.next
        prevNode.next = None
        while nextNode:
            midNode.next = prevNode #1
            prevNode = midNode #2
            midNode = nextNode #3
            nextNode = nextNode.next #4

        midNode.next = prevNode
        return midNode
