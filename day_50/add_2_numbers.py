"""
You are given two non-empty linked lists representing two non-negative integers. 
The digits are stored in reverse order, and each of their nodes contains a single digit. 
Add the two numbers and return the sum as a linked list.

You may assume the two numbers do not contain any leading zero, except the number 0 itself.
"""

class ListNode():

    def __init__(self,val=0,next=None):

        self.val = val
        self.next = next


l1 = ListNode(2)
l1.next = ListNode(4)
l1.next.next = ListNode(3)

l2 = ListNode(5)
l2.next = ListNode(6)
l2.next.next = ListNode(4)

class Solution():

    def addTwoNumber(self,l1,l2):

        dummy = ListNode(0)

        current = dummy

        carry = 0

        while l1 or l2 or carry:

            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0

            total = val1 + val2 + carry

            digit = total % 10
            carry = total // 10

            current.next = ListNode(digit)
            current = current.next

            if l1:

                l1 = l1.next

            if l2:

                l2 = l2.next

        return dummy.next


obj = Solution()

result = obj.addTwoNumber(l1,l2)

while result:

    print(result.val,end=" ")

    result = result.next


        