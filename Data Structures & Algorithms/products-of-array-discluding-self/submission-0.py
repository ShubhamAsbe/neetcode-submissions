class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)

        prefix = [nums[0]]
        for i in range(1, n):
            prefix.append(prefix[-1] * nums[i])

        postfix = [nums[-1]]
        for i in range(n - 2, -1, -1):
            postfix.append(postfix[-1] * nums[i])
        postfix.reverse()                            # fix 1: correct order

        ans = []
        for i in range(n):
            left = prefix[i - 1] if i > 0 else 1       # fix 2: stop before i
            right = postfix[i + 1] if i < n - 1 else 1 # fix 2: start after i
            ans.append(left * right)
        return ans