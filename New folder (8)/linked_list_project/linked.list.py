class Node:
    def __init__(self, data):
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
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def insert_at_position(self, position, data):
        if position < 0:
            print("Invalid position")
            return
        new_node = Node(data)
        if position == 0:
            self.insert_at_beginning(data)
            return
        current = self.head
        count = 0
        while current is not None and count < position - 1:
            current = current.next
            count += 1
        if current is None:
            print("Position out of range")
            return
        new_node.next = current.next
        current.next = new_node

    def delete_at_position(self, position):
        if self.head is None:
            print("List is empty")
            return
        if position < 0:
            print("Invalid position")
            return
        if position == 0:
            self.head = self.head.next
            return
        current = self.head
        count = 0
        while current.next is not None and count < position - 1:
            current = current.next
            count += 1
        if current.next is None:
            print("Position out of range")
            return
        current.next = current.next.next

    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")
