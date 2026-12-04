class Solution(object):
    def plusOne(self, digits):
        digits[-1] += 1
        indices = list(range(len(digits)-1, -1, -1))
        for i in indices:
            if digits[i] == 10 and i != 0:
                digits[i] = 0
                digits[i-1] += 1
            if i == 0 and digits[i] == 10:
                digits[i] = 0
                digits.insert(0, 1)
        return digits