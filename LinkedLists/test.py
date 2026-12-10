class Node: #used for creating nodes
    def __init__(self, value):
        new_node = None
        self.value = value
        self.next = None
        
class LinkedList:
    def __init__(self, value):
        # Create new node
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1
        
    def print_list(self):
        temp = self.head
        while temp is not None:
            print(temp.value)
            temp = temp.next

    # Add a value at the end
    def append(self, value):
        new_node = Node(value) # Create new node
        
        # If the list is empty, make both head and tail point to the new node:
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            # Set the next of the current tail to the new node
            self.tail.next = new_node
            # Set the tail to the new node, moving the tail over
            self.tail = new_node
        self.length += 1
        return True
    
    # Remove a value at the end
    def pop(self):
        # Scenario 1: we have no items
        if self.length == 0:
            return None
        # Scenario 2: 2+ items in a list
        temp = self.head
        pre = self.head
        while temp.next is not None:
            pre = temp
            temp = temp.next
        # Stop pointing to the last node
        self.tail = pre
        self.tail.next = None
        self.length -= 1
        # If the length started with 1 then it got to 0
        if self.length == 0:
            self.head = None
            self.tail = None
        return temp # returns the node we just removed

    # Add a value at the start
    def prepend(self, value):
        new_node = Node(value)
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
            self.tail.next = None
        else:
            temp = self.head
            self.head = new_node
            self.head.next = temp
            # alternative:
            # new_node.next = self.head
            # self.head = new_node
        self.length +=1
        return True
    
    def pop_first(self):
        if self.length == 0:
            return None
        temp = self.head
        self.head = self.head.next
        temp.next = None # Disconnects it from the next node
        self.length -=1
        # Edge case: started with 1 item and after pop_first, only one Node is left
        if self.length == 0:
            self.tail = None 
        return temp
    
    # Second version of pop_first - more explicit cases but a bit lengthier
    def pop_first_v2(self):
        if self.length == 0:
            return None 
        elif self.length == 1:
            temp = self.head
            self.head = None
            self.tail = None
            temp.next = None
            self.length -=1
            return temp
        else:
            temp = self.head
            self.head = self.head.next
            temp.next = None
            self.length -=1
            return temp
        
    def insert(self, index, value):
        return True

my_linked_list = LinkedList(1)
my_linked_list.append(2)
my_linked_list.append(3)
my_linked_list.append(4)
my_linked_list.append(5)
my_linked_list.pop()
my_linked_list.prepend(100)
my_linked_list.pop_first()
my_linked_list.print_list()