class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        cnt = 0
        dp = set([0])
        v = {0: 1}
        t = []

        if not amount:
            return 0

        while dp:
            cnt += 1
            t = set([])
            if min(list(dp)) > amount:
                return -1
            for i in dp:
                for j in coins:
                    if i + j == amount:
                        return cnt
                    if i + j not in v:
                        v[i + j] = 1
                        t.add(i + j)
            dp = t
        return -1

'''
        D = {0:0}
        coins.sort()
        for c in coins:
            D[c] = 1 
        for a in range(amount + 1):
            for c in coins:
                if a in D and a + c <= amount:
                    # bottom up DP
                    D[a + c] = min (D.get(a + c, 10001), D.get(a, 10001) + 1)

        #print(D)
        return D[amount] if (amount in D and D[amount] < 10001) else -1
'''