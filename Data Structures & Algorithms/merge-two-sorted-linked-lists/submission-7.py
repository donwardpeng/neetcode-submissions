# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1 and not list2:
            return list1
        theList = []
        if list1:
            while list1.next:
                theList.append(list1.val)
                list1 = list1.next
            theList.append(list1.val)
        if list2:
            while list2 and list2.next:
                theList.append(list2.val)
                list2 = list2.next
            theList.append(list2.val)
        # list1 = None
        # list2 = None
        theList.sort()
        head = ListNode(theList[0])
        currPtr = head
        for i in range(1, len(theList)):
            currPtr.next = ListNode(theList[i])
            currPtr = currPtr.next
        return head