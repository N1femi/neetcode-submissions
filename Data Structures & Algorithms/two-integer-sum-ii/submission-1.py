class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        """
        Understand: We must find 2 indices that add up to the given number target, in form [index1, index2] where index1<index2, they cannot be equal. O(1) constraint on space complexity
        P: Since the array is sorted I can expect each subsequent element to be greater than or equal to the previous. So I can set 2 pointers one at the left and on the right and have them tweak until the target is reached, otherwise...
        I
        R
        E
        """


        leftPtr = 0
        rightPtr = len(numbers) - 1

        while leftPtr < rightPtr:
            mySum = numbers[leftPtr] + numbers[rightPtr]

            if mySum > target:
                rightPtr -= 1
            elif mySum < target:
                leftPtr += 1
            else:
                leftPtr += 1
                rightPtr += 1
                return [leftPtr, rightPtr]
        
        