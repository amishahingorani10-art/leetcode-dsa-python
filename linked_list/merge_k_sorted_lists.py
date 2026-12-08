# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import heapq
from typing import List, Optional 
from itertools import count 
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        heap=[]
        counter=count()
        #add the first node of every linked list
        for node in lists:
            if node:
                heapq.heappush(heap,(node.val,next(counter),node))
        dummy=ListNode(0)
        current=dummy
        while heap:
            value, _, node=heapq.heappop(heap)
            current.next=node
            current=current.next
            #add the next node from the same list
            if node.next:
                heapq.heappush(
                    heap,
                    (node.next.val,next(counter),node.next)
                )
        return dummy.next
        