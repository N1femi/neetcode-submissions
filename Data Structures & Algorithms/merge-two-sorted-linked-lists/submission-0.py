# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        headNode = None
        lastNode = headNode

        while list1 and list2:
            if list1.val <= list2.val:
                
                if headNode == None:
                    print("List is empty")
                    headNode = list1
                    lastNode = headNode
                    list1 = list1.next
                else:
                    lastNode.next = list1
                    lastNode = lastNode.next
                    list1 = list1.next
            else:
                if headNode == None:
                    print("List is Empty")
                    headNode = list2
                    lastNode = headNode
                    list2 = list2.next
                else:
                    lastNode.next = list2
                    lastNode = lastNode.next
                    list2 = list2.next

        if headNode == None:
            return list1 if list1 else list2
            
        lastNode.next = list1 if list1 else list2

        return headNode