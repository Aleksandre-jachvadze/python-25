from linked_list import LinkedList

# Create a new linked list object
ll = LinkedList()

# Insert at the beginning
ll.insert_at_beginning(10)
ll.insert_at_beginning(5)

# Insert at the end
ll.insert_at_end(15)
ll.insert_at_end(20)

# Insert at a specific position
ll.insert_at_position(2, 12)  # 5 -> 10 -> 12 -> 15 -> 20

# Delete at a specific position
ll.delete_at_position(1)  # 5 -> 12 -> 15 -> 20

# Display the linked list
ll.display()
