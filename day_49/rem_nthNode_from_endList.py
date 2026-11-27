"""
Given the head of a linked list, remove the nth node from the end of the list and return its head.
"""

class ListNode():

    def __init__(self,val=0,next=None):

        self.val = val
        self.next = next

head = ListNode(1)
head.next = ListNode(2)
head.next.next = ListNode(3)
head.next.next.next = ListNode(4)
head.next.next.next.next = ListNode(5)


class Solution():

    def removeNthFromEnd(self,head,n=0):

        dummy = ListNode(0)
        dummy.next = head

        slow = dummy
        fast = dummy

        for i in range(n+1):

            fast = fast.next

        while fast:

            slow = slow.next
            fast = fast.next

        slow.next = slow.next.next

        return dummy.next

obj = Solution()

result = obj.removeNthFromEnd(head,n=2)

while result:

    print(result.val,end=" -> ")

    result = result.next

print(result)




        