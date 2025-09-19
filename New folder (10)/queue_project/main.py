from queue import Queue

# Create a new queue object
q = Queue()

# Enqueue elements into the queue
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

# Display current queue
q.display()  # [10, 20, 30]

# Dequeue element
print("Dequeued:", q.dequeue())  # 10

# Display after dequeue
q.display()  # [20, 30]

# Check if queue is empty
print("Is queue empty?", q.is_empty())  # False

# Dequeue remaining elements
q.dequeue()
q.dequeue()

# Check again
print("Is queue empty?", q.is_empty())  # True
