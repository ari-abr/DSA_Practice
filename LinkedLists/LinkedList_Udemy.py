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
    
    def get(self, index):
        # Edge case: index is invalid
        if index < 0 or index >= self.length:
            return None
        temp = self.head
        # Only go up to the node corresponding to the index
        for i in range(index):
            temp = temp.next
        #print(temp.value)
        return temp
    
        # Alternative lengthier version:
        #for i in range(self.length):
            #if i == index:
                #return temp
        #temp = temp.next
            
    def set_value(self, index, value):
        temp = self.get(index)
        if temp is not None:
            temp.value = value
            return True
        return False
    
    # Lengthier version without using the get method
    def set_value_v2(self, index, value):
        if index < 0 or index >= self.length:
            return False
        temp = self.head
        for i in range(index):
            temp = temp.next   
        temp.value = value
        return True        
        
    def insert(self, index, value):
        if index < 0 or index > self.length:
            return False
        # If inserting item at the very start, use the prepend method
        if index == 0:
            return self.prepend(value)
        # If inserting item at the very end, use the append method
        if index == self.length:
            return self.append(value)
        # Use the the node before where we want to insert it
        # 1) Make a new node with the value that we want to insert
        new_node = Node(value)
        # 2) Get the node before where we want to insert the value
        temp = self.get(index - 1)
        # 3) Set the pointer of the new node to point to the next node
        new_node.next = temp.next # or: self.get(index) 
        # 4) Set the pointer of the node before it to point to that inserted node
        temp.next = new_node
        self.length +=1
        return True
    
    def remove(self, index):
        if index < 0 or index >= self.length:
            return None # return none since we aren't returning a node
        # Removing item at the start of the list
        if index == 0:
            return self.pop_first()
        # Removing item at the end of the list
        if index == self.length - 1:
            return self.pop()
        # get item before the index
        prev = self.get(index - 1)
        temp = prev.next # can also do self.get(index), but that's less efficient for O
        prev.next = temp.next
        # Break off the removed item
        temp.next = None
        self.length -= 1
        return temp
    
    def reverse(self):
        # 1) Switch head and tail
        temp = self.head
        self.head = self.tail
        self.tail = temp
        # 2) Make pointers: before (item before temp) and after (item after temp)
        after = temp.next
        before = None
        
        # 3) Use these three vars: 1) before, 2) temp, and 3) after as we iterate through the list as we reverse it
        for _ in range(self.length): # could also do a while loop
            #4) Move the after over to the next node
            after = temp.next
            #5) Flip the temp pointer over, pointing backwards to "before"
            temp.next = before
            # Now there is a gap betweeen temp and after, to close the gap:
            #6) Point before to temp, moving it over
            before = temp 
            #7) Point temp to the same node as after, also moving it over
            temp = after
            # For last item, after and temp = None
        return True

    def find_middle_node(self):
        if self.head is None:
            return None
        # Set up 2 pointers: slow and fast
        slow = self.head
        fast = self.head
        # Keep moving the pointers over, with fast going twice as fast until it reaches None
        while fast.next is not None:
            slow = slow.next
            if fast.next is not None:
                fast = fast.next
            if fast.next is not None:
                fast = fast.next
        # Since that fast pointer is going twice as fast, when it's at the end, slow will be in the middle
        # So therefore, flow = middle node, return it
        return slow

    # LeetCode 876: Find Middle Node - Better solution
    def find_middle_node(self):
        slow = self.head
        fast = self.head
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
        return slow
    
    # Similar to: LeetCode 83: Remove Duplicates from Sorted List
    # Time: O(n^2) since there is a nested loop, there is a better O(n) solution with sets
    def remove_duplicates(self):
        if self.head is None:
            return self
            
        current = self.head
        runner = self.head
        
        while current is not None:
            # Start runner at the current node
            runner = current
            # Check all nodes after current
            while runner.next is not None:
                # Check whether the next node is a duplicate
                if runner.next.value == current.value:
                    # Remove the duplicate by skipping it
                    runner.next = runner.next.next
                    # Update the length
                    self.length -= 1
                # If there isn't a duplicate, move the runner forward
                else:
                    runner = runner.next
            # Move current over to the next node
            current = current.next
        return self
    
    # Similar to LeetCode 1290: Binary to Decimal
    # Time: O(n^2)
    def binary_to_decimal(self):
        current = self.head
        num = 0
        
        while current is not None:
            # building a base-2 number, so I double what I have and add the next digit
            num = num * 2 + current.value
            current = current.next
                
        return num
    
    # Similar to LeetCode 86: Partition List
    def partition_list(self, x):
        dummy_lower = Node(0)
        prev_lower = dummy_lower
        
        dummy_upper = Node(0)
        prev_upper = dummy_upper
        
        temp = self.head
        
        while temp:
            if temp.value < x:
                prev_lower.next = temp
                prev_lower = temp
            if temp.value >= x:
                prev_upper.next = temp
                prev_upper = temp
            temp = temp.next
        
        prev_lower.next = dummy_upper.next
        prev_upper.next = None
        self.head = dummy_lower.next
        
    # Similar to LeetCode 2: Add Two Numbers
    def add_two_numbers(self, other):
        # Create a LinkedList with a dummy head.
        result = LinkedList(0)
    
        # temp must point to the actual dummy Node, not the LinkedList object.
        temp = result.head
    
        temp1 = self.head
        temp2 = other.head
    
        carry = 0
    
        # Continue while either list has nodes or there is a remaining carry.
        while temp1 is not None or temp2 is not None or carry == 1:
            a = 0
            b = 0
    
            # Get the current digit from the first list.
            if temp1:
                a = temp1.value
                temp1 = temp1.next
    
            # Get the current digit from the second list.
            if temp2:
                b = temp2.value
                temp2 = temp2.next
    
            # Add both digits and the carry.
            total = a + b + carry
    
            # Calculate the new digit and carry.
            digit = total % 10
            carry = total // 10
    
            # Create and attach the new node.
            new_node = Node(digit)
            temp.next = new_node
            temp = temp.next
    
            result.length += 1
    
        # Remove the dummy node from the beginning.
        result.head = result.head.next
        result.length -= 1
    
        # Return the LinkedList object so we can call print_list().
        return result
    
    
# LeetCode #92: Reverse Linked List II
# Approach: Iterative Reversal (Node Insertion)
# Reverse the portion of the linked list between start_index
# and end_index while keeping the rest of the list unchanged.
# Time Complexity: O(n), Traverse the list to reach start_index, Reverse the specified section.
# Space Complexity: O(1)
# Note: This custom LinkedList implementation uses 0-based indices.
def reverse_between(self, start_index, end_index):
    # Create a dummy node before the head.
    # This simplifies the reversal when start_index is 0.
    dummy_node = Node(0)
    dummy_node.next = self.head

    # prev will point to the node immediately BEFORE the section we want to reverse.
    prev = dummy_node

    # Move prev to the node immediately before start_index.
    for i in range(start_index):
        prev = prev.next

    # current points to the FIRST node in the section being reversed, will eventually become the last node of the reversed section.
    current = prev.next

    # Repeatedly move the node after current to the beginning of the section being reversed.
    for j in range(end_index - start_index):
        # Save the node immediately after current - this is the node we want to move.
        node_to_move = current.next

        # Remove node_to_move from its original position by connecting current to the node after node_to_move.
        current.next = node_to_move.next

        # Insert node_to_move immediately after prev.
        node_to_move.next = prev.next
        prev.next = node_to_move

    # Update the head in case the original first node was moved.
    self.head = dummy_node.next

    # Return the updated LinkedList.
    return self

# Similar to Leetcode 19: LeetCode 19: Find Kth Node from End
# Time: O(n) since fast and slow walk the whole list once
# Space: O(1): only things created are just the pointers
def find_kth_from_end(ll, k):
    # Edge case: empty list
    if ll.head is None:
        return None
    
    # Both pointers start at the head.
    slow = ll.head
    fast = ll.head
    # Move the fast over k times to keep a distance between fast and slow of k
    for i in range(k):
        # Edge case: k is bigger than the list, so fast runs off the end
        if fast is None:
            return None
        fast = fast.next
          
    # Move both together. The gap stays k, so when fast
    # runs off the end, slow is k nodes from the end.
    # (With k = 0 there's no gap, so slow ends up as None.)
    # Let the fast go one step past the last node  
    while fast is not None:
        slow = slow.next
        fast = fast.next

    return slow
    # Another solution: walk the list once to count the notes
    # Then walk again from head, taking n - k steps

my_linked_list = LinkedList("A")
my_linked_list.append("B")
my_linked_list.append("C")
my_linked_list.append("D")
my_linked_list.append("E")
#my_linked_list.pop()
#my_linked_list.prepend(100)
#my_linked_list.pop_first()
#my_linked_list.prepend(0)
#my_linked_list.print_list()
#my_linked_list.insert(2, "Z")
#my_linked_list.remove(2)
my_linked_list.reverse()
my_linked_list.print_list()