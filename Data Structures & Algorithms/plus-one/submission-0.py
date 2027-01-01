class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:

        # 9 9 9 
        carry = 1

        res = []

        for d in digits[::-1]:

            if carry + d  >9:
                carry = 1
                d = 0
            else:
                d = carry + d
                carry = 0
            res.append(d)

        if carry:
            res.append(carry)
        res.reverse()
        return res