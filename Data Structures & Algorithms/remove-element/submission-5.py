class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # Remove from the last position in the array if the array
        # is not empty (i.e. length is non-zero).
        def removeEnd(arr):
            if len(arr) > 0:
                arr.pop(len(arr)-1)
        # Remove value at index i before shifting elements to the left.
        # Assuming i is a valid index.
        def removeMiddle(arr, i, length):
            # Shift starting from i + 1 to end.
            for index in range(i + 1, length):
                arr[index - 1] = arr[index]
            arr.pop(len(arr)-1)
            # No need to 'remove' arr[i], since we already shifted
        i=0
        while i < len(nums):
            print(f'iter: {i}')
            if nums[i]==val:
                if i==(len(nums)-1):
                    removeEnd(nums)
                    i += 1
                else:
                    removeMiddle(nums, i, len(nums))
            else:
                i += 1
        if not nums:
            nums = List[int]
            return 0
        else:
            return len(nums)
