import heapq


# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def mergeKLists(self, lists):
        """
        :type lists: List[Optional[ListNode]]
        :rtype: Optional[ListNode]
        """
        heap = []
        for idx, node in enumerate(lists):
            if node is not None:
                heapq.heappush(heap, (node.val, idx, node))

        dummy = ListNode(0)
        tail = dummy

        while heap:
            _, idx, node = heapq.heappop(heap)
            tail.next = node
            tail = tail.next

            if node.next is not None:
                heapq.heappush(heap, (node.next.val, idx, node.next))

        return dummy.next