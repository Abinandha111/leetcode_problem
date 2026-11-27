"""
Given the head of a linked list and an integer val, 
remove all the nodes of the linked list that has Node.val == val, and return the new head.
"""

class ListNode():

    def __init__(self,val=0,next=None):

        self.val = val
        self.next = next

head = ListNode(1)
head.next = ListNode(2)
head.next.next = ListNode(6)
head.next.next.next = ListNode(3)
head.next.next.next.next = ListNode(4)
head.next.next.next.next.next = ListNode(5)
head.next.next.next.next.next.next = ListNode(6)

class Solution:
    def removeNode(self,head,val=0):

        dummy = ListNode(0)
        dummy.next = head

        current = dummy

        while current.next:

            if current.next.val == val :
                current.next = current.next.next

            else:

                current = current.next

        return dummy.next

obj = Solution()

result = obj.removeNode(head,val=6)


while result:
    print(result.val,end=" -> ")
    result = result.next

print("None")



            