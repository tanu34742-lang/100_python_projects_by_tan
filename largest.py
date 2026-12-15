class Solution(object):
    def largestNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: str
        """
        # 1. Convert integers to strings
        str_nums = [str(num) for num in nums]
        
        # 2. Define custom comparison function
        def compare(x, y):
            if x + y > y + x:
                return -1
            elif x + y < y + x:
                return 1
            else:
                return 0
                
        # 3. Sort using the custom comparator
        str_nums.sort(key=cmp_to_key(compare))
        
        # 4. Handle edge case where all numbers are 0 (e.g., [0, 0])
        if str_nums[0] == "0":
            return "0"
            
        # 5. Join and return the final string
        return "".join(str_nums)
