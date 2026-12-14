class ListNode:
    def __init__(self, val, next_node=None):
        self.val = val
        self.next = next_node

class LinkedList:
    
    def __init__(self):
        self.head = ListNode(-1)
        self.tail = self.head
    
    def get(self, index: int) -> int:
        i = 0
        cur_node = self.head.next
        while cur_node != None:
            if index == i:
                return cur_node.val
            cur_node = cur_node.next
            i += 1
        return -1

    def insertHead(self, val: int) -> None:
        new_node = ListNode(val)
        new_node.next = self.head.next
        self.head.next = new_node
        if new_node.next == None:
            self.tail = new_node

    def insertTail(self, val: int) -> None:
        self.tail.next = ListNode(val)
        self.tail = self.tail.next
       
    def remove(self, index: int) -> bool:
        i = 0
        cur_node = self.head
        # move until the node (before index)
        while i < index and cur_node != None:
            i += 1
            cur_node = cur_node.next
        
        if cur_node and cur_node.next != None:
            if cur_node.next == self.tail:
                self.tail = cur_node
            cur_node.next = cur_node.next.next
            return True
        return False

    def getValues(self) -> List[int]:
        cur_node = self.head.next
        array = []
        while cur_node != None:
            array.append(cur_node.val)
            cur_node = cur_node.next
        return array
        