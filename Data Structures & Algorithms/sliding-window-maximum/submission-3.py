class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        l = r = 0
        # need a montonic queue
        output = []
        queue = collections.deque()

        while r < len(nums):

            while queue and nums[queue[-1]] < nums[r]:
                queue.pop()

            queue.append(r)

            # check if leftside out of bounds
            if l > queue[0]:
                queue.popleft()

            # once the window is big enough:
            if r - l + 1 == k:
                output.append(nums[queue[0]])
                l += 1


            r += 1 

        return output