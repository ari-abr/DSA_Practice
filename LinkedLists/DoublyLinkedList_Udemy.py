class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.prev = None 
           
class DoublyLinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1
    
    def print_list(self):
        temp = self.head
        while temp is not None:
            print(temp.value)
            temp = temp.next
            
    def append(self, value):
        new_node = Node(value)
        
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            temp = self.head
            while temp.next is not None:
                temp = temp.next
            temp.next = new_node
            new_node.prev = temp
            new_node.next = None
            self.tail = new_node
        self.length += 1
        return True
    
    def pop(self):
        if self.head is None:
            return None
            
        if self.head.next is None:
            temp = self.head
            self.head = None
            self.tail = None
            self.length = 0
            return temp
        
        temp = self.head
        while temp.next.next is not None:
            temp = temp.next
        last_node = temp.next
        temp.next = None
        last_node.prev = None
        self.tail = temp
        self.length -= 1
        
        return last_node
    
    def prepend(self, value):
        new_node = Node(value)
    
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
            
        self.length += 1
        return True
    
    def pop_first(self):
        if self.head is None:
            return None
        
        temp = self.head
        if self.head.next is None:
            self.head = None
            self.tail = None
        else:
            self.head = temp.next
            self.head.prev = None
            temp.next = None
        self.length -= 1 
        return temp 

    # This is a slightly more optimized solution (still O(n) but a bit better)
    def get(self, index):
        if index < 0 or index > self.length - 1:
            return None
        
        # Index is in the 1st half of the list
        if index < self.length / 2:
            temp = self.head
            for i in range(index):
                temp = temp.next
                
        # Index is in the 2nd half of the list
        else:
            temp = self.tail
            for i in range(self.length-1, index, -1):
                temp = temp.prev
        
        return temp  
    
    def set_value(self, index, value):
        if index < 0 or index > self.length - 1:
            return False
        
        my_node = self.get(index)
        my_node.value = value

        return True
    
    def insert(self, index, value):
        if index < 0 or index > self.length:
            return False
        if index == 0:
            self.prepend(value)
            return True
        if index == self.length:
            self.append(value)
            return True
        
        new_node = Node(value)
        temp = self.head
        for i in range(index - 1):
            temp = temp.next
        
        after = temp.next
        new_node.next = after
        new_node.prev = temp
        temp.next = new_node
        after.prev = new_node
        
        self.length += 1
        
        return True
    
    def remove(self, index):
        if index < 0 or index >= self.length:
            return None
        if index == self.length - 1:
            return self.pop()
        if index == 0:
            return self.pop_first()
        
        to_remove = self.get(index)
        before = to_remove.prev
        after = to_remove.next
        
        after.prev = before
        before.next = after
        
        to_remove.prev = None
        to_remove.next = None
        
        self.length -= 1
        
        return to_remove
    
    def is_palindrome(self):
        temp1 = self.head
        temp2 = self.tail
        
        for i in range(self.length // 2):
            if temp1.value != temp2.value:
                return False
            temp1 = temp1.next
            temp2 = temp2.prev
            
        return True
    
my_doubly_linked_list = DoublyLinkedList(7)
my_doubly_linked_list.print_list()
    