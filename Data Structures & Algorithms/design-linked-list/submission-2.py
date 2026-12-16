class ListNode:
    def __init__(self, val, nextNode=None, prevNode=None):
        self.val = val
        self.next = nextNode
        self.prev = prevNode

class MyLinkedList:
    def __init__(self):
        self.head = ListNode(0)
        self.tail = ListNode(0)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0
    
    # get prev node with index (for valid index only)
    def getPrevNode(self, index: int) -> ListNode:
        # if index less than half of size start from head
        if index < self.size // 2:
            cur_node = self.head
            for _ in range(index):
                cur_node = cur_node.next
        else:
            cur_node = self.tail
            for _ in range(self.size - index + 1):
                cur_node = cur_node.prev
        return cur_node

    def get(self, index: int) -> int:
        # check if out of range
        if index >= self.size:
            return -1
        return self.getPrevNode(index).next.val

    def addAtHead(self, val: int) -> None:
        self.addAtIndex(0, val)

    def addAtTail(self, val: int) -> None:
        self.addAtIndex(self.size, val)

    def addAtIndex(self, index: int, val: int) -> None:
        if index > self.size:
            return

        new_node = ListNode(val)
        prev_node = self.getPrevNode(index)
        cur_node = self.getPrevNode(index).next
        
        # prev_node (head) -> new_node -> cur_node
        prev_node.next = new_node
        cur_node.prev = new_node
        new_node.prev = prev_node
        new_node.next = cur_node

        self.size += 1

    def deleteAtIndex(self, index: int) -> None:
        if index >= self.size:
            return
        prev_node = self.getPrevNode(index)
        node = prev_node.next.next

        # prev_node -> cur_node -> node
        # prev_node -> node
        prev_node.next = node
        node.prev = prev_node
        
        self.size -= 1



# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)