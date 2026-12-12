class Solution:
    def fractionalKnapsack(self, val, wt, cap):
        # Your code goes here

        items = sorted(
            ((v / w, v, w) for v, w in zip(val, wt) if w > 0),
            key=lambda x: x[0],
            reverse=True,
        )

        total_value = 0.0
        remaining = cap

        for ratio, v, w in items:
            if remaining <= 0:
                break
            if w <= remaining:
                total_value += v
                remaining -= w
            else:
                total_value += ratio * remaining
                remaining = 0

        return total_value

        