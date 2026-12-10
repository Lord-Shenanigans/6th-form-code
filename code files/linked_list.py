import time


def create_node(value):
    # This returns a dictionary of each node with it's value and pointer
    return {'value': value, 'next': None}

def prepend_node(head, value):
    # Add a new node at the head, and return the head
    node = create_node(value)
    node['next'] = head
    head = node
    return head

def append_node(head, value):
    # Add a new node at the end, and returns the head
    node = create_node(value)
    currentNode = head
    if currentNode == None:
        head = prepend_node(head,value)
        return head
    while currentNode['next'] != None:
        currentNode = currentNode['next']
    currentNode['next'] = node
    return head

def delete_node(head, value):
    if head is None:
        print("Empty list. nothing to delete")
        return None
    if head['value'] == value:
        current = head
        current['value'] = 'deleted'
        head = current['next']
        return head
    current = head
    while current['next'] is not None:
        if current['next']['value'] == value:
            temp = current['next']
            current['next'] = temp['next']
            temp['value'] = 'deleted'
            return head
        current = current['next']
    print(f"Error: Value {value} not found. Cannot delete")
    return head

def insert_after(head,  new_value, target_value):
    # Adds the node with value new_value after target_value and returns head
    if head is None:
        print("Empty list, can't add after", target_value)
        return None

    # Start traversal to find the target node
    current = head
    while current is not None:
        # Check if the current node is the target
        if current['value'] == target_value:
            # Found the target node. Insert the new node after it.
            new_node = create_node(new_value)

            # 1. Link new node to the rest of the list
            new_node['next'] = current['next']

            # 2. Link the current (target) node to the new node
            current['next'] = new_node

            print("Inserted", new_value, "after", target_value)
            return head

        # Move to the next node
        current = current['next']

    # Target node is not in list, so can't add after
    print(f"Error: Value {target_value} not found. Cannot insert.")
    return head

def print_list(head):

    nodes = []
    current = head
    while current is not None:
        nodes.append(str(current['value']))
        current = current['next']
        time.sleep(0.1)
    print(" -> ".join(nodes) + " -> None")
    time.sleep(1)

def main_menu():

    head = None

    while True:
        time.sleep(0.5)
        print("Linked List Operations:")
        time.sleep(0.05)
        print("  1. Append")
        time.sleep(0.05)
        print("  2. Prepend")
        time.sleep(0.05)
        print("  3. Insert after")
        time.sleep(0.05)
        print("  4. Delete")
        time.sleep(0.05)
        print("  5. Print")
        time.sleep(0.05)
        print("  6. Quit")
        time.sleep(0.1)
        choice = input("Enter your choice (1-6): ")
        time.sleep(0.2)

        if choice == '1':
            value = int(input("  Enter value to append: "))
            head = append_node(head, value)
            print()

        elif choice == '2':
            value = int(input("  Enter value to prepend: "))
            head = prepend_node(head, value)
            print()

        elif choice == '3':
            after = int(input("  Enter value this should be placed after: "))
            value = int(input("  Enter value to insert: "))
            head = insert_after(head, value, after)
            print()

        elif choice == '4':
            value = int(input("  Enter value to delete: "))
            head = delete_node(head, value)
            print()

        elif choice == '5':
            print_list(head)
            print()

        elif choice == '6':
            print("Exiting.")
            time.sleep(0.5)
            print("Exiting..")
            time.sleep(0.5)
            print("Exiting...")
            time.sleep(0.5)
            print("Exited")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 6.")

if __name__ == "__main__":
    main_menu()
