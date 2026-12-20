class ListNode:
    def __init__(self, val, prev=None, next=None):
        self.prev = prev
        self.next = next
        self.val = val

class BrowserHistory:

    def __init__(self, homepage: str):
        self.cur = ListNode(homepage)

    def visit(self, url: str) -> None:
        # node -> self.cur -> new_node
        new_node = ListNode(url)

        self.cur.next = new_node
        new_node.prev = self.cur
        self.cur = new_node

    def back(self, steps: int) -> str:
        while steps != 0:
            if self.cur.prev == None:
                break
            else:
                self.cur = self.cur.prev
                
            steps -= 1
        return self.cur.val

    def forward(self, steps: int) -> str:
        while steps != 0:
            if self.cur.next == None:
                break
            else:
                self.cur = self.cur.next
            
            steps -= 1
        return self.cur.val

# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)