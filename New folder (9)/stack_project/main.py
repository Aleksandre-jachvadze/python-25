from stack import Stack

# Create a new stack object
s = Stack()

# Push elements onto the stack
s.push(10)
s.push(20)
s.push(30)

# Display current stack
s.display()  # [10, 20, 30]

# Peek top element
print("Top element:", s.peek())  # 30

# Pop element
print("Popped:", s.pop())  # 30

# Display after pop
s.display()  # [10, 20]

# Check if stack is empty
print("Is stack empty?", s.is_empty())  # False

# Pop remaining elements
s.pop()
s.pop()

# Check again
print("Is stack empty?", s.is_empty())  # True
