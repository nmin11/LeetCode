class Solution:
    def jobScheduling(self, startTime: list[int], endTime: list[int], profit: list[int]) -> int:
        n = len(profit)
        jobs = [(endTime[i], startTime[i], profit[i]) for i in range(n)]
        jobs.sort()
        ends = [jobs[i][0] for i in range(n)]

        dp = [0] * n
        dp[0] = jobs[0][2]

        for i in range(1, n):
            cur_start = jobs[i][1]
            cur_profit = jobs[i][2]

            lo, hi = 0, i - 1
            j = -1
            while lo <= hi:
                mid = (lo + hi) // 2
                if ends[mid] <= cur_start:
                    j = mid
                    lo = mid + 1
                else:
                    hi = mid - 1
            
            take = cur_profit
            if j >= 0:
                take += dp[j]
            
            dp[i] = max(dp[i-1], take)
        
        return dp[n-1]
        