class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # h = number of hours to eat the bananas
        
        # k = bananas-per-hour eating rate
        # if a pile has less than k bananas, you may finish eating the pile, but you can not eat from another pile in the same hour
        l, r = 1, max(piles)
        result = r

        while l <= r:
            k = (l + r) // 2
            counter = 0
            for pile in piles:
                counter += math.ceil(pile / k)

            if counter <= h:
                result = min(result, k)
                r = k - 1
            else:
                l = k + 1

        return result