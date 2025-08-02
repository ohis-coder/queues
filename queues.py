from collections import deque

queue = deque()

queue.append(5)
queue.append(6)
queue.append(8)


print(queue)

firstIn = queue.popleft()
lastIn = queue.pop()

print(f'This is the First In: {firstIn}, and this is out Last In: {lastIn}')

