from scipy.optimize import linprog

c = [-40, -30]

# Constraints:
# x + y <= 48
# y >= 2x  ->  2x - y <= 0
A_ub = [
    [1, 1],
    [2, -1]
]
b_ub = [48, 0]

# x >= 0, y >= 0
bounds = [(0, None), (0, None)]

res = linprog(c=c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method="highs")

x, y = res.x
profit = 40*x + 30*y

print("x =", x)
print("y =", y)
print("max profit =", profit)
