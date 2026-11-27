"""
A linked list of length n is given such that each node contains an additional random pointer, which could point to any node in the list, or null.

Construct a deep copy of the list. The deep copy should consist of exactly n brand new nodes, where each new node has its value set to the value of its corresponding original node. 
Both the next and random pointer of the new nodes should point to new nodes in the copied list such that the pointers in the original list and copied list represent the same list state. 
None of the pointers in the new list should point to nodes in the original list.

For example, if there are two nodes X and Y in the original list, where X.random --> Y, then for the corresponding two nodes x and y in the copied list, x.random --> y.

Return the head of the copied linked list.

The linked list is represented in the input/output as a list of n nodes. Each node is represented as a pair of [val, random_index] where:

val: an integer representing Node.val
random_index: the index of the node (range from 0 to n-1) that the random pointer points to, or null if it does not point to any node.
Your code will only be given the head of the original linked list.

"""


class Node():

    def __init__(self,val=0,next=None,random=None):

        self.val = val
        self.next = next
        self.random = random


# Input creation
head = Node(7)
head.next = Node(13)
head.next.next = Node(11)
head.next.next.next = Node(10)
head.next.next.next.next = Node(2)

head.next.random = head
head.next.next.random = head.next
head.next.next.next.random = head.next.next
head.next.next.next.next.random = head.next.next.next

class Solution():

    def copyRandomList(self,head):

        oldToCopy = {None:None}

        cur = head

        while cur:

            copy = Node(cur.val)

            oldToCopy[cur] = copy

            cur = cur.next

        cur = head

        while cur:

            copy = oldToCopy[cur] 

            copy.next = oldToCopy[cur.next]
            copy.random = oldToCopy[cur.random]

            cur = cur.next

        return oldToCopy[head]


obj = Solution()

result = obj.copyRandomList(head)

node = []

cur = result

while cur:

    node.append(cur)

    cur = cur.next

output = []

for i in node:

    random_index = node.index(i.random) if i.random else None

    output.append([i.val,random_index])

print(output)