# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1 and not list2:
            return list1
        unsortedList = []
        if list1:
            while list1.next:
                unsortedList.append(list1.val)
                list1 = list1.next
            unsortedList.append(list1.val)
        if list2:
            while list2 and list2.next:
                unsortedList.append(list2.val)
                list2 = list2.next
            unsortedList.append(list2.val)

        print(f'unsortedList = {unsortedList}')
        unsortedList.sort()
        sortedList = unsortedList
        print(f'sortedList = {sortedList}')
        head = ListNode(sortedList[0])
        currPtr = head
        for i in range(1, len(sortedList)):
            print(f'in loop - sortedList[i] = {sortedList[i]}')
            currPtr.next = ListNode(sortedList[i])
            currPtr = currPtr.next
        return head