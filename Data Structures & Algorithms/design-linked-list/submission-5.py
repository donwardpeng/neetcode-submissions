class MyLinkedList:
    def __init__(self):
        self.head = None
        self.length = 0

    class ListNode:
        def __init__(self, val=0, prev=None, next=None):
            self.val = val
            self.prev = prev
            self.next = next

    def get(self, index: int) -> int:
        if(index not in range(0, self.length)):
            return -1
        else:
            retVal = self.head
            for i in range(0, index):
                retVal = retVal.next
            return -1 if retVal is None else retVal.val  

    def addAtHead(self, val: int) -> None:
        if not self.head:
            self.head = self.ListNode(val, None, None)
        else:
            newHead = self.ListNode(val, None, self.head)
            self.head.prev = newHead
            self.head = newHead
        self.length += 1

    def addAtTail(self, val: int) -> None:
        if not self.head:
            self.head = self.ListNode(val, None, None)
        else:
            newTail = self.ListNode(val, None, None)
            ptr = self.head
            while ptr:
                if not ptr.next:
                    ptr.next = newTail
                    newTail.prev = ptr
                    ptr = ptr.next
                ptr = ptr.next
        self.length += 1

    def addAtIndex(self, index: int, val: int) -> None:
        if not self.head:
            self.head = self.ListNode(val, None, None)
        elif index > self.length:
            return None
        elif index == self.length:
            self.addAtTail(val)
        else:
            newNode = self.ListNode(val, None, None)
            indexNode = self.head
            for i in range(0, index-1):
                indexNode = indexNode.next
            newNode.prev = indexNode
            newNode.next = indexNode.next
            indexNode.next = newNode
            indexNode.prev = indexNode
        self.length += 1

    def deleteAtIndex(self, index: int) -> None:
        indexNode = self.head
        if index <= (self.length - 1):
            for i in range(0, index-1):
                indexNode = indexNode.next
            if indexNode.next and indexNode.next.next:
                indexNode.next = indexNode.next.next 
                indexNode.next.prev = indexNode
            else:
                indexNode.next = None
            self.length -= 1


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)
