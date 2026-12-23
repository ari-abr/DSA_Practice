# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# LeetCode 206: Reverse Linked List
# Time: O(n) since fast and slow walk the whole list once
# Space: O(1): only things created are just the pointers
def reverseList(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None:
            return head

        # Switch head and tail
        temp = head
        tail = head

        while tail.next is not None:
            tail = tail.next

        head = tail
        tail = temp

        # Add pointers: before, temp, and after
        before = None
        after = temp.next

        while temp is not None:
            after = temp.next
            temp.next = before
            before = temp
            temp = after
        
        return head

# LeetCode 206: Reverse Linked List
def reverseList_v2(self, head): 
    # Initialize pointers
    before = None       # Previous node (will become the new next node)
    temp = head         # Current node we're working on
    
    # Iterate through every node until we reach the end
    # Remember: 1. Save the next node (after).
    # 2. Reverse the current node's pointer (temp.next = before).
    # 3. Move the previous pointer forward (before = temp).
    # 4. Advance to the next node (temp = after).
    while temp is not None:
        # 1. Save the next node so we don't lose access to the remaining list
        after = temp.next
        # 2. Reverse the current node's pointer to point backwards
        temp.next = before
        # 3. Move 'before' forward to the current node
        # The reversed portion of the list now includes this node
        before = temp
        # 4. Move 'temp' forward to the next unprocessed node
        temp = after

    # Return the new head (the last node of the original list)
    return before
    

# LeetCode 876: Find Middle Node - Better solution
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
def find_middle_node(self, head):
    slow = self.head
    fast = self.head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    return slow
    
# LeetCode 141: Has Loop / Has Cycle
def has_loop(self, head):
    # Both pointers start at the head.
    slow = head
    fast = head
    # Keep going while fast can take two more steps.
    # If fast runs out of list, there's no loop.
    while fast is not None and fast.next is not None:
        slow = slow.next          # one step
        fast = fast.next.next     # two steps
        # Compare after moving. Both started on head,
        # so comparing first would always say True.
        if slow == fast:
            return True           # fast caught slow inside a loop
    # fast reached the end, so the list has no loop.
    return False
    
# LeetCode 19: Find Kth Node from End
# Time: O(n) since fast and slow walk the whole list once
# Space: O(1): only things created are just the pointers
def removeNthFromEnd(self, head, n):
    if head is None or head.next is None:
        return None

    fast = head
    slow = head
    pre_slow = head

    # Find the length of the linked list
    length = 0
    while fast is not None:
        fast = fast.next
        length += 1

    # Special case: removing the head
    if n == length:
        return head.next

    # Find the Nth node from the end
    for i in range(length - n):
        slow = slow.next

    # Find the node before the Nth node
    for i in range(length - n - 1):
        pre_slow = pre_slow.next

    # Remove the Nth node
    pre_slow.next = slow.next

    return head

# LeetCode: Remove Duplicates from Sorted List
# Time: O(n^2) since there is a nested loop, there is a better O(n) solution with sets
def deleteDuplicates(self, head):
    if head is None or head.next is None:
        return head
    
    # Set up runners
    current = head
    runner = head

    # Go through each node of the list
    while current is not None:
        runner = current
        # Start at the current node, go through the remaining nodes in that list

        while runner is not None and runner.next is not None:
            # Check the next value to see if we found a duplicate
            if runner.next.val == current.val:
                # If there is a duplicate, skip over that duplicate, deleting it
                runner.next = runner.next.next
            # If we haven't found a duplicate, keep going through the list
            else:
                runner = runner.next
        # Move current over
        current = current.next
        
    return head

# LeetCode 1290: Binary to Decimal
# Time: O(n)
def getDecimalValue(self, head: ListNode | None) -> int:
    temp = head
    num = 0

    # Go through the list
    while temp is not None:
        # number = old number * 2 (since we are in base 2) + current value (0 or 1)
        num = num * 2 + temp.val
        temp = temp.next
    
    return num

# similar version but making a list
def getDecimalValue_v2(self, head):
    temp = head
    nums = []
    
    # Append all numbers in a linked list to a list
    while temp is not None:
        nums.append(temp.val)
        temp = temp.next

    num = 0
    num2 = 0
    # Go through that list in reverse
    for item in reversed(nums):
        # If a number is 1, calculate 2 ^ num2 and add it to our number
        if item == 1:
            num += pow(2,num2)
        num2 +=1
        
    return num


# LeetCode 86: Partition List
# Approach: Two Linked Lists (Dummy Nodes)
# This solution partitions a linked list around the value x.
# All nodes with values < x come first, followed by
# nodes with values greater than or equal to x.
# Time Complexity: O(n)
def partition(self, head: ListNode | None, x: int) -> ListNode | None:
    # Create a dummy head for the LOWER list (values < x).
    # prev_lower tracks the last node in this list.
    dummy_lower = ListNode(0)
    prev_lower = dummy_lower

    # Create a dummy head for the UPPER list (values >= x).
    # prev_upper tracks the last node in this list.
    dummy_upper = ListNode(0)
    prev_upper = dummy_upper

    # Use temp to traverse the original linked list.
    temp = head

    while temp:
        # If the current node's value < x, append it to the LOWER list.
        if temp.val < x:
            prev_lower.next = temp
            # Move prev_lower forward to the newly added node.
            prev_lower = temp

        # If the current node's value >= x, append it to the UPPER list.
        if temp.val >= x:
            prev_upper.next = temp
            # Move prev_upper forward to the newly added node.
            prev_upper = temp

        # Move to the next node in the original linked list.
        temp = temp.next

    # Connect the end of the LOWER list to the beginning
    # of the UPPER list, combining both partitions.
    prev_lower.next = dummy_upper.next

    # Terminate the UPPER list with None.
    # This prevents unwanted leftover connections from the original list.
    prev_upper.next = None

    # The actual head is the first node after dummy_lower.
    head = dummy_lower.next

    return head


# LeetCode #2: Add Two Numbers
#
# Approach: Linked List Traversal + Carry
# Traverse both linked lists simultaneously, adding corresponding digits.
# Use a carry variable to handle sums greater than or equal to 10.
# Build a new linked list containing the resulting digits.
#
# Time Complexity: O(max(m, n)): traverse both linked lists once, where m and n are their lengths.
# Space Complexity: O(max(m, n))
def addTwoNumbers(l1, l2):
    result = ListNode(0)
    temp = result # tracks the last node in the result list.

    # Pointers used to traverse the two input linked lists.
    temp1 = l1
    temp2 = l2

    carry = 0  # Stores any value carried over from the previous addition

    # Continue while either list has nodes remaining or there is a carry.
    # The carry condition handles cases like 99 + 1 = 100.
    while temp1 is not None or temp2 is not None or carry == 1:
        # Default each digit to 0 in case one list is shorter.
        a = 0
        b = 0

        # Get the current digit from the first list, then advance its pointer.
        if temp1:
            a = temp1.val
            temp1 = temp1.next

        if temp2:
            b = temp2.val
            temp2 = temp2.next

        # Add the two digits and calculate the digit for this position.
        # Modulo 10 removes the carry portion of the sum.
        digit = (a + b) % 10

        # Add the carry from the previous position, if one exists.
        if carry == 1:
            digit += 1

        # If the digit reaches 10, wrap it back to 0.
        if digit == 10:
            digit = 0

        # Determine whether this addition generates a new carry.
        # Include the previous carry in the calculation.
        if (a + b + carry) >= 10:
            carry = 1
        else:
            carry = 0

        # Create a new node containing the calculated digit.
        new_node = ListNode(digit)
        # Attach the new node to the end of the result linked list.
        temp.next = new_node
        # Advance temp to the newly added node.
        temp = temp.next

    # Skip the dummy node to get the actual beginning of the result list.
    result = result.next
    return result

# LeetCode 2: Add Two Numbers
def addTwoNumbers_v2(l1, l2):
    result = ListNode(0)
    temp1 = l1
    temp2 = l2

    num1 = []
    while temp1:
        num1.append(temp1.val)
        temp1 = temp1.next

    num2 = []
    while temp2:
        num2.append(temp2.val)
        temp2 = temp2.next

    num1.reverse()
    num2.reverse()

    num1_joined = int("".join(map(str,num1)))
    num2_joined = int("".join(map(str,num2)))

    sum = num1_joined + num2_joined
    sum_list = str(sum)
    sum_list = list(map(int, sum_list))
    sum_list.reverse()

    temp = result
    for item in sum_list:
        new_node = ListNode(item)
        temp.next = new_node
        temp = temp.next
    
    result = result.next
    
    return result
    

# LeetCode #92: Reverse Linked List II
# Approach: Iterative Reversal (Node Insertion)
# Reverse the portion of the linked list between positions left and right.
# All nodes outside this section remain in their original positions.
# Time Complexity: O(n)
#   - Traverse the list to reach the node before left.
#   - Reverse the specified section using pointer manipulation.
# Space Complexity: O(1) - Only a constant number of pointers are used
# Note: LeetCode uses 1-based indexing for left and right.
def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:

    # Create a dummy node before the original head.
    # This simplifies handling cases where left = 1.
    dummy_node = ListNode(0)
    dummy_node.next = head

    # prev will point to the node immediately BEFORE
    # the section we want to reverse.
    prev = dummy_node

    # Move prev to the node immediately before position left.
    for i in range(left - 1):
        prev = prev.next

    # current points to the FIRST node in the section being reversed.
    # It stays in this position throughout the reversal.
    current = prev.next

    # Repeatedly move the node after current to the beginning
    # of the section being reversed.
    for i in range(right - left):

        # Save the node immediately after current.
        # This is the node we want to move.
        node_to_move = current.next

        # Remove node_to_move from its original position
        # by connecting current to the node after node_to_move.
        current.next = node_to_move.next

        # Insert node_to_move immediately after prev.
        # This places it at the beginning of the reversed section.
        node_to_move.next = prev.next
        prev.next = node_to_move

    # Move past the dummy node to get the actual head.
    # This is important when the original head has changed.
    dummy_node = dummy_node.next

    return dummy_node
    
    
# LeetCode #24: Swap Nodes in Pairs
#
# Approach: Iterative Pointer Manipulation + Dummy Node
# Swap every two adjacent nodes in the linked list without changing their values.
#
# Time Complexity: O(n) - Traverse the linked list, processing two nodes at a time.
# Space Complexity: O(1) - Use only a constant number of pointers and one dummy node.
def swapPairs(self, head: ListNode | None) -> ListNode | None:

    # Create a dummy node to simplify swapping when the head changes.
    dummy_node = ListNode(0)
    dummy_node.next = head

    # prev tracks the node immediately before the pair being swapped.
    prev = dummy_node
    temp = dummy_node.next

    # Continue while there are at least two nodes to swap.
    while temp and temp.next:
        # Save the second node in the pair.
        after = temp.next
        # Connect the first node to the node after the pair.
        temp.next = after.next
        # Reverse the connection between the two nodes.
        after.next = prev.next
        # Connect the previous section to the swapped pair.
        prev.next = after
        # Move to the next pair.
        prev = temp
        temp = temp.next

    # Skip the dummy node to get the updated head.
    dummy_node = dummy_node.next

    return dummy_node

# Leetcode # 21: Merge Two Sorted Lists
def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
    if list1 is None:
        return list2
    if list2 is None:
        return list1

    myPointer = None
    myPointer_head = None

    while list1 or list2:
        if myPointer_head == None:
            if list1.val < list2.val:
                myPointer = list1
                list1 = list1.next
            else:
                myPointer = list2
                list2 = list2.next
            myPointer_head = myPointer
        if list1 and list2:
            if list1.val <= list2.val:
                myPointer.next = list1
                list1 = list1.next
            else:
                myPointer.next = list2
                list2 = list2.next
            myPointer = myPointer.next
        if list1 and list2 is None:
            myPointer.next = list1
            break
        if list2 and list1 is None:
            myPointer.next = list2
            break

    return myPointer_head