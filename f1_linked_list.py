class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
        else:
            cur = self.head

            while cur.next:
                cur = cur.next
        
            cur.next = new_node

    def insert_after(self, prev_node: Node, data):
        if prev_node is None:
            print("Попереднього вузла не існує.")
            return
        
        new_node = Node(data)
        new_node.next = prev_node.next
        prev_node.next = new_node

    def delete_node(self, key: int):
        cur = self.head

        if cur and cur.data == key:
            self.head = cur.next
            cur = None
            return
        
        prev = None

        while cur and cur.data != key:
            prev = cur
            cur = cur.next

        if cur is None:
            return
        
        prev.next = cur.next
        cur = None

    def search_element(self, data: int) -> Node | None:
        cur = self.head

        while cur:
            if cur.data == data:
                return cur
        
            cur = cur.next

        return None

    def print_list(self):
        current = self.head

        while current:
            print(current.data)
            current = current.next

    def reverse_list(self):
        cur = self.head
        prev = None

        while cur:
            next_node = cur.next
            cur.next = prev
            prev = cur
            cur = next_node

        self.head = prev

    def merge_sort(self, head):
        if head is None or head.next is None:
            return head

        slow = head
        fast = head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        right_half = slow.next
        slow.next = None

        left = self.merge_sort(head)
        right = self.merge_sort(right_half)

        return self.merge(left, right)


    def merge(self, left, right):
        if left is None:
            return right
        
        if right is None:
            return left

        if left.data <= right.data:
            result = left
            result.next = self.merge(left.next, right)
        else:
            result = right
            result.next = self.merge(left, right.next)

        return result
    

def merge_two_sorted_lists(list1, list2):
    temp = Node(0)
    tail = temp

    while list1 is not None and list2 is not None:
        if list1.data <= list2.data:
            tail.next = list1 
            list1 = list1.next
        else:
            tail.next = list2 
            list2 = list2.next
            
        tail = tail.next

    if list1 is not None:
        tail.next = list1
    else:
        tail.next = list2

    return temp.next
        


if __name__ == "__main__":
    llist_1 = LinkedList()
    llist_1.insert_at_beginning(22)
    llist_1.insert_at_end(1)
    llist_1.insert_at_end(34)

    print("Зв'язний список 1:")
    llist_1.print_list()

    llist_1.head = llist_1.merge_sort(llist_1.head)
    print("\nВідсортований список 1:")
    llist_1.print_list()

    llist_2 = LinkedList()
    llist_2.insert_at_beginning(99)
    llist_2.insert_at_end(8)
    llist_2.insert_at_end(56)
    llist_2.insert_at_end(31)

    llist_2.head = llist_2.merge_sort(llist_2.head)
    print("\nВідсортований список 2:")
    llist_2.print_list()

    merged_head = merge_two_sorted_lists(llist_1.head, llist_2.head)

    # Створюємо новий об'єкт списку для результату
    result_list = LinkedList()
    result_list.head = merged_head

    print("\nОб'єднаний відсортований список:")
    result_list.print_list()

    result_list.reverse_list()
    print("\nОб'єднаний список у зворотному порядку:")
    result_list.print_list()



            


