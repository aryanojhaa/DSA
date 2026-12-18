class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        # Start one pointer at the beginning and one at the end
        left, right = 0, len(numbers) - 1
        
        # Continue until the pointers meet
        while left < right:
            current_sum = numbers[left] + numbers[right]
            
            if current_sum == target:
                # Problem asks for 1-indexed array, so add 1 to both indices
                return [left + 1, right + 1]
            
            elif current_sum < target:
                # Sum is too small, move left pointer right to increase the sum
                left += 1
            
            else:
                # Sum is too big, move right pointer left to decrease the sum
                right -= 1
                
        # Fallback (though the problem guarantees a solution)
        return []