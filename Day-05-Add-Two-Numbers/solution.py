class Solution(object):
    def addTwoNumbers(self, l1, l2):
        dummy = ListNode(0)
        current = dummy
        carry = 0
        while l1 is not None or l2 is not None or carry != 0:
            if l1 is None and l2 is None:
                num = carry
            elif l1 is None and l2 is not None:
                num = 0 + l2.val + carry
                l2 = l2.next
            elif l1 is not None and l2 is None:
                num = l1.val + 0 + carry
                l1 = l1.next
            else:
                num = l1.val + l2.val + carry
                l1 = l1.next
                l2 = l2.next
            carry = num // 10
            digit = num % 10
            current.next = ListNode(digit)
            current = current.next
        return dummy.next
