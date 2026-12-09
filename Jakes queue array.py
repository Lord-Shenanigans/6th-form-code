import time

length = int(input("How long a queue do you want? "))

queue_array = [None] * length
front = 0
rear = 0
addToStart = 0
hasLooped = False

def circle():
    global addToStart
    if addToStart > 0 and queue_array[rear] != None:
        addToStart -= 1
        return True

def enqueue(item):
  global rear
  global hasLooped
  if is_full():
    print("Can't add any more items")
  else:
    if rear < front and addToStart == 0:
          print("Can't add any more items")
    else:
        if rear < front and circle() == True or hasLooped == False:
            queue_array[rear] = item
            print("Sucessfully added", item)
            rear +=1
        else:
            print("Can't add any more items")
        if rear == length and addToStart > 0:
            rear = 0
            hasLooped = True

def dequeue():
  global front
  global addToStart
  if is_empty():
    print("Nothing to return")
    return None
  else:
    item = queue_array[front]
    front+=1
    addToStart +=1
    return item

def size():
    if  hasLooped == False:
        return rear - front
    else:
        return length - addToStart

def peek():
  if is_empty():
    print("Nothing in queue")
    return None
  else:
    return queue_array[front]

def is_full():
    global rear
    global hasLooped
    if rear == length and addToStart > 0:
        rear = 0
        hasLooped = True
    return rear == length

def is_empty():
    empty = False
    if hasLooped == False:
        empty = rear == front
        return empty
    else:
        empty = addToStart == length
        return empty


while True:
  time.sleep(0.1)
  print()
  option = int(input("Enter 1 to enqueue, 2 to dequeue, 3 to find the length, 4 to peek, 5 to check if full, 6 to check if empty, 7 to quit, 8 to get the values of front and rear "))
  match option:
    case 1:
      item = input("What do you wish to add ")
      enqueue(item)
      print(queue_array)
      print("front:",front, "rear:",rear)
    case 2:
      item = dequeue()
      print("Your item is:", item)
      print(queue_array)
      print("front:",front, "rear:",rear)
    case 3:
      queue_length = size()
      print("The queue_length is", queue_length)
    case 4:
      item = peek()
      print("The next item will be:", item)
    case 5:
      if is_full():
        print("The queue is full")
      else:
        print("The queue is not full")
    case 6:
      if is_empty():
        print("The queue is empty")
      else:
        print("There are items in the queue")
    case 7:
      break
    case 8:
        print(front)
        print(rear)
        print(addToStart)
    case _:
        print("That isn't an option")

print(queue_array)
