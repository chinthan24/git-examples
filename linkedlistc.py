# Define a Node class for the linked list
class Node:
    def __init__(self, data):  # ✅ double underscores
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):  # ✅ double underscores
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = new_node

    def delete(self, key):
        # If the list is empty
        if not self.head:
            print("List is empty. Nothing to delete.")
            return

        # If the head node is the one to delete
        if self.head.data == key:
            self.head = self.head.next
            return

        # Otherwise, search for the key
        current = self.head
        prev = None
        while current and current.data != key:
            prev = current
            current = current.next

        # If key not found
        if not current:
            print(f"Value {key} not found in the list.")
            return

        # Unlink the node from linked list
        prev.next = current.next

    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

# Example usage:
if __name__ == "__main__":  # ✅ double underscores
    ll = LinkedList()
    ll.append(1)
    ll.append(2)
    ll.append(3)
    ll.display()  # 1 -> 2 -> 3 -> None

    ll.delete(2)
    ll.display()  # 1 -> 3 -> None

    ll.delete(1)
    ll.display()  # 3 -> None

    ll.delete(5)  # Value 5 not found
