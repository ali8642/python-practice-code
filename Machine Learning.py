import matplotlib.pyplot as plt
from scipy import stats

x = [7, 6, 3, 7, 1, 5, 9]
y = [23, 91, 76, 49, 83, 24, 77]

slope, intercept, r_value, p_value, std_err = stats.linregress(x, y)

def predict(x):
    return slope * x + intercept

regression_slope = 