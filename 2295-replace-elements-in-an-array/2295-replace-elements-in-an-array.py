class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        hash_map={value:i for i,value in enumerate(nums)}
        for old_val,new_val in operations:
            index=hash_map[old_val]
            nums[index]=new_val
            del hash_map[old_val]
            hash_map[new_val]=index
        return nums
        

        