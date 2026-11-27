"""
You are given the heads of two sorted linked lists list1 and list2.

Merge the two lists into one sorted list. The list should be made by splicing together the nodes of the first two lists.

Return the head of the merged linked list.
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


def mergeTwoList(list1,list2):

    dummy = ListNode(0)

    tail = dummy

    while list1 and list2:

        if list1.val < list2.val:
            tail.next = list1
            list1 = list1.next

        else:

            tail.next = list2
            list2 = list2.next

        tail = tail.next

    if list1:

        tail.next=list1

    elif list2:

        tail.next = list2

    return dummy.next



result = mergeTwoList(l1, l2)

current = result

while current:
    print(current.val, end=" ")
    current = current.next