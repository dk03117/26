# simple_queue.py
from collections import deque

queue = deque()  # empty queue

# Enqueue
queue.append(1)
queue.append(2)
queue.append(3)
print("Queue:", queue)

# Dequeue
print("Dequeued:", queue.popleft())
print("Queue after dequeue:", queue)
