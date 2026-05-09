class Node:
    def __init__(self, val):
        self.val  = val
        self.next = None

class CircularLinkedList:
    def __init__(self):
        self.head = None
        self._size = 0

    def append(self, val):
        node = Node(val)
        if not self.head:
            self.head = node
            node.next = self.head
        else:
            cur = self.head
            while cur.next != self.head:
                cur = cur.next
            cur.next = node
            node.next = self.head
        self._size += 1

    def delete(self, val):
        if not self.head: return
        if self.head.val == val:
            if self._size == 1:
                self.head = None
            else:
                cur = self.head
                while cur.next != self.head: cur = cur.next
                cur.next = self.head.next
                self.head = self.head.next
            self._size -= 1
            return
        cur = self.head
        while cur.next != self.head:
            if cur.next.val == val:
                cur.next = cur.next.next
                self._size -= 1
                return
            cur = cur.next

    def to_list(self):
        if not self.head: return []
        result, cur = [], self.head
        while True:
            result.append(cur.val)
            cur = cur.next
            if cur == self.head: break
        return result

    def josephus(self, k):
        """Josephus muammosi — har k-chi kishi chiqadi."""
        if not self.head: return None
        cur = self.head
        while self._size > 1:
            for _ in range(k-1): cur = cur.next
            print(f"  Chiqdi: {cur.val}")
            nxt = cur.next
            self.delete(cur.val)
            cur = nxt
        return self.head.val

if __name__ == "__main__":
    cll = CircularLinkedList()
    for v in [1,2,3,4,5]: cll.append(v)
    print("Ro'yxat:", cll.to_list())

    cll.delete(3)
    print("3 o'chirildi:", cll.to_list())

    cll2 = CircularLinkedList()
    for v in [1,2,3,4,5,6,7]: cll2.append(v)
    winner = cll2.josephus(3)
    print(f"G'olib: {winner}")
