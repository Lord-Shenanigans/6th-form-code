import time

length = int(input("How tall should the stack be? "))

stack_array = [None] * length
top = 0

def push(item):
    global top
    if is_full():
        print("Can't add any more items")
    else:
        stack_array[top] = item
        top += 1
        print("Successfully added", item)

def pop():
    global top
    if is_empty():
        print("Nothing to remove")
        return None
    else:
        top -= 1
        item = stack_array[top]
        return item

def peek():
    if is_empty():
        print("Nothing in stack")
        return None
    else:
        return stack_array[top-1]

def is_full():
    return top == length

def is_empty():
    return top == 0

def size():
    return top

while True:
    time.sleep(0.1)
    option = int(input("Enter 1 to push, 2 to pop, 3 to find the length, 4 to peek, 5 to check if full, 6 to check if empty, 7 to quit "))
    match option:
     case 1:
        item = input("What do you wish to add? ")
        push(item)
     case 2:
         item = pop()
         print("Your item is:", item)
     case 3:
         stack_length = size()
         print("The queue_length is", stack_length)
     case 4:
      item = peek()
      print("The next item will be:", item)
     case 5:
      if is_full():
        print("The stack is full")
      else:
        print("The stack is not full")
     case 6:
      if is_empty():
        print("The stack is empty")
      else:
        print("There are items in the stack")
     case 7:
         print(stack_array)
         print(top)
         break
     case _:
        print("That isn't an option")
