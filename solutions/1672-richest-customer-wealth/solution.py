class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        wealth=0
        for customer in accounts:
            total=sum(customer)
            if total > wealth:
                wealth=total
        return wealth