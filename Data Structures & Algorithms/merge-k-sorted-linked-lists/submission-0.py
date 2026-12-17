# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        import heapq

        h = []
        counter = 0
        for li in lists:
            head = li
            if head is not None:
                heapq.heappush(h, (head.val, counter, head))
                counter += 1
        
        dummy = tail = ListNode()
        while len(h) > 0:
            val, _, small = heapq.heappop(h)
            tail.next = small
            tail = small
            if small.next is not None:
                heapq.heappush(h, (small.next.val, counter, small.next))
                counter += 1
        return dummy.next