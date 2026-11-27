"""
Given the head of a singly linked list, reverse the list, and return the reversed list.
"""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

head = ListNode(1)
head.next = ListNode(2)
head.next.next = ListNode(3)
head.next.next.next = ListNode(-4)


def reversedList(head):

    if not head:
        return None

    newHead = head

    if head.next:
        newHead = reversedList(head.next)
        head.next.next = head

    head.next = None

    return newHead

result = reversedList(head)

current = result

while current:

    print(current.val,end=" -> ")

    current=current.next

print("None")
