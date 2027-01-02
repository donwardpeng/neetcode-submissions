class ListNode:
    def __init__(self, val:str, prev: None, next: None):
        self.val = val
        self.next = next
        self.prev = prev

class BrowserHistory:

    def __init__(self, homepage: str):
        self.head = ListNode('', None, None)
        self.tail = ListNode('', None, None)
        curr = ListNode(homepage, self.head, self.tail)
        prev = self.head
        next = self.tail
        curr.prev = prev
        curr.next = next
        prev.next = curr
        next.prev = curr
        # print('====')
        #debug below
        curr = self.head
        # while curr:
        #     print(f'init - curr.val = {curr.val} ')
        #     curr = curr.next
        self.visiting = self.head.next
        # print(f'retval=null: init - self.visiting.val = {self.visiting.val}')
        # self.forwardmoves = 0


    def visit(self, url: str) -> None:
        prev = self.visiting
        next = self.tail
        curr = ListNode(url, prev, next)
        prev.next = curr
        next.prev = curr
        self.visiting = curr
        #debug below
        # curr = self.head
        # print(f'retval=null: visit - self.visiting.val = {self.visiting.val} ')
        


    def back(self, steps: int) -> str:
        while self.visiting and steps>0:
            self.visiting = self.visiting.prev
            steps -= 1
        if self.visiting and self.visiting!=self.head and steps==0:
            # print (f'retval={self.visiting.val}: back - self.visiting.val = {self.visiting.val}' )
            return self.visiting.val
        # print (f'retval={self.head.next.val}: back - 2nd - self.head.next.val = {self.head.next.val}' )
        self.visiting = self.head.next
        return self.head.next.val
        

    def forward(self, steps: int) -> str:
        while self.visiting and steps>0:
            self.visiting = self.visiting.next
            steps -= 1
        if self.visiting and self.visiting!=self.tail and steps==0:
            # print (f'retval={self.visiting.val}: forward - self.visiting.val = {self.visiting.val}' )
            return self.visiting.val
        # print (f'retval={self.tail.prev.val}: forward - 2nd - self.tail.prev.val = {self.tail.prev.val}' )
        self.visiting = self.tail.prev
        return self.tail.prev.val

# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)