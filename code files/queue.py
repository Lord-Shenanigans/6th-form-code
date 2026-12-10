
import time

length = int(input("How long a queue do you want? "))

queue_array = [None] * length
front = 0
rear = 0
temp = 0
lastmove = None

def enqueue(item):
  global rear
  global temp
  global lastmove
  if is_rear() and front == 0:          # If the rear is at the end of the array and no items have been removed it won't loop back.
    print("Can't add any more items")
  elif is_rear() and front > 0:         # If the rear is at the end of the loop and the front is not at the start, it will loop back.
      rear = 0
      queue_array[rear] = item
      rear += 1
      lastmove = "rear"
      print("Sucessfully added", item)
  elif rear < front or rear > front:    # If the rear is either before or after the front an item will be added the queue.
      queue_array[rear] = item
      rear += 1
      lastmove = "rear"
      print("Successfully added", item)
  elif temp == 0:                       # This is just for the first item added to the queue.
      queue_array[rear] = item
      rear += 1
      temp = 1
      lastmove = "rear"
  elif is_empty() and is_rear() == False:
      queue_array[rear] = item
      rear += 1
      lastmove = "rear"
      print("successfully added", item)
  elif is_empty() and is_rear() == True:
      rear = 0
      queue_array[rear] = item
      rear += 1
      lastmove = "rear"
  else:
      print("Can't add any more items")

def dequeue():
  global front
  global lastmove
  if is_empty():
    print("Nothing to return")
    return None
  elif is_end() == False:       # If the front is NOT at the end of the queue remove the item.
      item = queue_array[front]
      front += 1
      lastmove = "front"
      return item
  elif is_end() == True:        # If it is at the end, go back to the start and remove the item.
      front = 0
      item = queue_array[front]
      front += 1
      lastmove = "front"
      return item

def size():
  if rear >= front and temp == 0:
      return rear-front
  elif rear == front and temp > 0:
      return rear + length - front
  else:
      return rear + length - front

def peek():
  if is_end() or is_empty():
    print("Nothing in queue")
    return None
  else:
    return queue_array[front]

def is_rear():
    return rear == length

def rear_is_front():
    return rear == front

def is_full():
    return rear == front

def full():
    return (is_full() and lastmove  == "rear")

def is_empty():
    return (is_full() and lastmove == "front")

def is_end():
    return front >= length

while True:
  time.sleep(0.1)
  option = int(input("Enter 1 to enqueue, 2 to dequeue, 3 to find the length, 4 to peek, 5 to check if full, 6 to check if empty, 7 to quit "))
  match option:
    case 1:
      item = input("What do you wish to add? ")
      enqueue(item)
      print(queue_array)
      print("front:",front, "rear:",rear)
      # lastmove = "rear"
      # print("lastmove:",lastmove)
      print(" ")
    case 2:
      item = dequeue()
      print("Your item is:", item)
      print(queue_array)
      print("front:",front, "rear:",rear)
      # lastmove = "front"
      # print("lastmove:",lastmove)
      print(" ")
    case 3:
      queue_length = size()
      print("The queue_length is", queue_length)
      # print(queue_array)
      # print("front:",front, "rear:",rear)
      print(" ")
    case 4:
      item = peek()
      print("The next item will be:", item)
      # print(queue_array)
      # print("front:",front, "rear:",rear)
      print(" ")
    case 5:
      if full():
        print("The queue is full")
        # print(queue_array)
        # print("front:",front, "rear:",rear)
        print(" ")
      else:
        print("The queue is not full")
        # print(queue_array)
        # print("front:",front, "rear:",rear)
        print(" ")
    case 6:
      if is_empty():
        print("The queue is empty")
        # print(queue_array)
        # print("front:",front, "rear:",rear)
        print(" ")
      else:
        print("There are items in the queue")
        # print(queue_array)
        # print("front:",front, "rear:",rear)
        print(" ")
    case 7:
        print(queue_array)
        print("front:",front, "rear:",rear)
        print(" ")
        break
    case _:
        print("That isn't an option")
        print(" ")
