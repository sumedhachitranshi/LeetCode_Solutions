# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseKGroup(self, head, k):
        """
        :type head: Optional[ListNode]
        :type k: int
        :rtype: Optional[ListNode]
        """
        if k == 1 or head is None:
            return head

        dummy = ListNode(0, head)
        group_prev = dummy

        while True:
            # Locate the kth node from group_prev
            kth = group_prev
            for _ in range(k):
                kth = kth.next
                if kth is None:
                    return dummy.next

            group_start = group_prev.next
            group_next = kth.next

            # Reverse nodes from group_start through kth
            prev = group_next
            curr = group_start
            while curr is not group_next:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt

            # Stitch reversed group back into the main list
            group_prev.next = kth
            group_prev = group_start