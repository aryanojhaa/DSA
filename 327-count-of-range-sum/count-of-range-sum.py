from typing import List

class SegmentTree:
    class Node:
        def __init__(self, l, r):
            self.l = l
            self.r = r
            self.sum = 0
            self.lChild = None
            self.rChild = None
    
    def __init__(self, nums):
        self.root = self._build(nums, 0, len(nums) - 1)
    
    def _build(self, nums, l, r):
        node = self.Node(l, r)
        
        if l == r:
            node.sum = nums[l]
            return node
        
        mid = (l + r) // 2
        node.lChild = self._build(nums, l, mid)
        node.rChild = self._build(nums, mid + 1, r)
        node.sum = node.lChild.sum + node.rChild.sum
        
        return node
    
    def _point_update(self, node, index, value):
        if node.l == node.r:
            node.sum = value
            return
        
        mid = (node.l + node.r) // 2
        if index <= mid:
            self._point_update(node.lChild, index, value)
        else:
            self._point_update(node.rChild, index, value)
        node.sum = node.lChild.sum + node.rChild.sum
    
    def _range_query(self, node, l, r):
        if l > node.r or r < node.l:
            return 0
        
        if l <= node.l and r >= node.r:
            return node.sum
        
        return self._range_query(node.lChild, l, r) + self._range_query(node.rChild, l, r)
    
    def update(self, index, val):
        self._point_update(self.root, index, val)
    
    def range_query(self, left, right):
        return self._range_query(self.root, left, right)

def valueToIndexMap(input_list):
    sorted_unique = sorted(set(input_list))
    return {val: i for i, val in enumerate(sorted_unique)}

class Solution:
    def countRangeSum(self, nums: List[int], lower: int, upper: int) -> int:
        n = len(nums)
        prefix_sum = [0] * (n + 1)
        for i in range(n):
            prefix_sum[i + 1] = prefix_sum[i] + nums[i]
        
        all_values = []
        for s in prefix_sum:
            all_values.extend([s, s - upper, s - lower])
        
        mp = valueToIndexMap(all_values)
        compressed_size = len(mp)
        
        freq = [0] * compressed_size
        st = SegmentTree(freq)
        
        result = 0
        for i in range(n + 1):
            if i > 0:
                left_bound = prefix_sum[i] - upper
                right_bound = prefix_sum[i] - lower
                
                left_idx = mp[left_bound]
                right_idx = mp[right_bound]
                
                result += st.range_query(left_idx, right_idx)
            
            curr_idx = mp[prefix_sum[i]]
            curr_freq = st.range_query(curr_idx, curr_idx)
            st.update(curr_idx, curr_freq + 1)
        
        return result