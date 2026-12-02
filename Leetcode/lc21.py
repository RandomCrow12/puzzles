# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        list3 = ListNode() #dummy node to the left of our list to track where the head is
        cur = list3

        while list1 and list2: # while both nodes exist/ have value
            if list1.val < list2.val:
                cur.next = list1 #next ptr set to where we are in list1
                cur = list1 #current node we are at set to that node
                list1 = list1.next #moving to the tail
            else:
                cur.next = list2
                cur = list2
                list2 = list2.next
 
        cur.next = list1 if list1 else list2
 
        return list3.next
