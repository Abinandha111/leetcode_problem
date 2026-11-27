"""
You are given the head of a singly linked-list. The list can be represented as:

L0 → L1 → … → Ln - 1 → Ln
Reorder the list to be on the following form:

L0 → Ln → L1 → Ln - 1 → L2 → Ln - 2 → …
You may not modify the values in the list's nodes. Only nodes themselves may be changed.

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

    def reorderList(self,head):

        slow = head
        fast = head

        while fast and fast.next:

            slow = slow.next
            fast = fast.next.next

        cur = slow.next
        slow.next = None

        prev = None

        while cur:

            nextNode = cur.next
            cur.next = prev
            prev = cur
            cur = nextNode

        first = head
        second = prev

        while second:

            temp1 = first.next
            temp2 = second.next

            first.next = second
            second.next = temp1


            first = temp1
            second = temp2

        return head


obj = Solution()

result = obj.reorderList(head)

while result:

    print(result.val,end=" -> ")
    result =  result.next

print("None")