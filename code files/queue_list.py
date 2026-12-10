import time

queue_list = []
maxSize = int(input("What is the max size? "))

def enqueue(item):
    if isFull():
        print("Can't add any more items")
    else:
        queue_list.append(item)
        print("successfully added", item)

def dequeue():
    if isEmpty():
        print("Can't remove any more items")
    else:
        return queue_list.pop(0)

def isEmpty():
    return queueLength() == 0

def isFull():
    return queueLength() == maxSize

def peek():
    if isEmpty():
        print("Nothing in queue")
        return None
    else:
        return queue_list[0]

def queueLength():
    return len(queue_list)

while True:
      time.sleep(0.1)
      option = int(input("Enter 1 to enqueue, 2 to dequeue, 3 to find the length, 4 to peek, 5 to check if full, 6 to check if empty, 7 to quit "))
      match option:
        case 1:
          item = input("What do you wish to add? ")
          print(" ")
          enqueue(item)
        case 2:
          item = dequeue()
          print("Your item is:", item)
          print(" ")
        case 3:
          print("The queue length is", queueLength())
          print(" ")
        case 4:
          item = peek()
          print("The next item will be:", item)
          print(" ")
        case 5:
          if isFull():
            print("The queue is full")
            print(" ")
          else:
            print("The queue is not full")
            print(" ")
        case 6:
          if isEmpty():
            print("The queue is empty")
            print(" ")
          else:
            print("There is", queueLength(), "item(s) in the queue")
            print(" ")
        case 7:
            print(queue_list)
            break
        case _:
            print("That isn't an option")
            print(" ")
