import matplotlib.pyplot as plt
import numpy as np

# Set random seed for reproducibility
np.random.seed(42)

# ==============================================================================
# PROBLEM SET 1: Simulating Customer Clicks Using a Bernoulli Random Variable
# ==============================================================================

# Theoretical Parameter Setup
p = 0.30
sample_size = 20

# ------------------------------------------------------------------------------
# Step 1: Identify the random variable
# ------------------------------------------------------------------------------
"""
Answers for Step 1:
- What does X = 1 represent? The customer clicked the promotional link (Click).
- What does X = 0 represent? The customer did not click the promotional link (No Click).
- What are the possible values of X? {0, 1}
- Is X a discrete or continuous random variable? Discrete.
- Which probability distribution is suitable for X? Bernoulli distribution (or Binomial with n=1).
"""

# ------------------------------------------------------------------------------
# Step 2: Write the theoretical PMF
# ------------------------------------------------------------------------------
# P(X = x) = p^x * (1 - p)^(1 - x) for x in {0, 1}
p_x0_theory = 1 - p  # 0.70
p_x1_theory = p  # 0.30

print("=== Step 2: Theoretical PMF ===")
print(f"P(X = 0) = {p_x0_theory:.2f}")
print(f"P(X = 1) = {p_x1_theory:.2f}\n")

# ------------------------------------------------------------------------------
# Step 3: Generate outcomes for 20 customers
# ------------------------------------------------------------------------------
samples = np.random.binomial(n=1, p=p, size=sample_size)

print("=== Step 3: Generated Samples ===")
print("Generated outcomes (20 customers):", samples)

"""
Answers for Step 3:
- How many observations were generated? 20
- What does each zero represent? A customer who did not click the link.
- What does each one represent? A customer who clicked the link.
- Are your generated observations the same as the theoretical probabilities?
  No, generated observations are individual realizations (0 or 1), while theoretical
  probabilities represent expected long-run relative frequencies.
"""

# ------------------------------------------------------------------------------
# Step 4: Count clicks and non-clicks
# ------------------------------------------------------------------------------
number_of_clicks = np.sum(samples == 1)
number_of_non_clicks = np.sum(samples == 0)

print("\n=== Step 4: Counts ===")
print("Number of clicks:", number_of_clicks)
print("Number of non-clicks:", number_of_non_clicks)

"""
Answers for Step 4:
- How many customers clicked? number_of_clicks (e.g., 5)
- How many customers did not click? number_of_non_clicks (e.g., 15)
- Do the two counts add up to 20? Yes (number_of_clicks + number_of_non_clicks = 20).
"""

# ------------------------------------------------------------------------------
# Step 5: Calculate the empirical PMF
# ------------------------------------------------------------------------------
p_x0_emp = number_of_non_clicks / sample_size
p_x1_emp = number_of_clicks / sample_size

print("\n=== Step 5: Empirical PMF ===")
print(f"Empirical P(X = 0): {p_x0_emp:.2f}")
print(f"Empirical P(X = 1): {p_x1_emp:.2f}\n")

# ------------------------------------------------------------------------------
# Step 6: Compare empirical and theoretical PMFs
# ------------------------------------------------------------------------------
"""
Answers for Step 6:
- Is the empirical probability of a click exactly 0.30?
  Not necessarily (depends on random sampling variation for n=20).
- Which outcome has the larger probability?
  X = 0 (Non-click, probability ~0.70).
- Why are the empirical and theoretical probabilities different?
  Due to sampling variability (random fluctuations) inherent in small sample sizes (n = 20).
"""

# ------------------------------------------------------------------------------
# Step 7: Plot empirical and theoretical PMFs
# ------------------------------------------------------------------------------
x = np.array([0, 1])
width = 0.35

plt.figure(figsize=(8, 5))
plt.bar(
    x - width / 2,
    [p_x0_theory, p_x1_theory],
    width,
    label="Theoretical",
    color="skyblue",
)
plt.bar(
    x + width / 2,
    [p_x0_emp, p_x1_emp],
    width,
    label="Empirical",
    color="orange",
)
plt.xlabel("Random Variable X (0 = Non-click, 1 = Click)")
plt.ylabel("Probability")
plt.title("Comparison of Theoretical and Empirical PMFs (N = 20)")
plt.xticks(x, ["X = 0", "X = 1"])
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.7)
plt.show()

# ------------------------------------------------------------------------------
# Step 8 & 10: Theoretical expectation and variance
# ------------------------------------------------------------------------------
exp_theory = p  # E[X] = p
var_theory = p * (1 - p)  # Var(X) = p*(1-p)

# ------------------------------------------------------------------------------
# Step 9 & 11: Empirical expectation and variance
# ------------------------------------------------------------------------------
exp_emp = np.mean(samples)
var_emp = np.var(samples, ddof=0)  # Population variance of sample

# ------------------------------------------------------------------------------
# Step 12: Prepare the final result table
# ------------------------------------------------------------------------------
exp_diff = abs(exp_theory - exp_emp)
var_diff = abs(var_theory - var_emp)

print("=== Step 12: Final Result Table ===")
print(
    f"{'Measure':<15} | {'Theoretical value':<18} | {'Empirical value':<16} | {'Absolute difference':<19}"
)
print("-" * 75)
print(
    f"{'Expectation':<15} | {exp_theory:<18.4f} | {exp_emp:<16.4f} | {exp_diff:<19.4f}"
)
print(
    f"{'Variance':<15} | {var_theory:<18.4f} | {var_emp:<16.4f} | {var_diff:<19.4f}\n"
)

# ------------------------------------------------------------------------------
# Step 13: Check Effect of Sample Size
# ------------------------------------------------------------------------------
sample_sizes = [10, 100, 1000, 10000]

print("=== Step 13: Effect of Sample Size ===")
print(
    f"{'Sample size':<12} | {'Empirical P(X=0)':<18} | {'Empirical P(X=1)':<18} | {'Empirical mean':<16} | {'Empirical variance':<18}"
)
print("-" * 92)

for n in sample_sizes:
    s = np.random.binomial(n=1, p=p, size=n)
    p0 = np.mean(s == 0)
    p1 = np.mean(s == 1)
    mean_val = np.mean(s)
    var_val = np.var(s)
    print(
        f"{n:<12} | {p0:<18.4f} | {p1:<18.4f} | {mean_val:<16.4f} | {var_val:<18.4f}"
    )


# ==============================================================================
# PROBLEM SET 2: ML Use Case: Number of Fraudulent Transactions Flagged
# ==============================================================================

# Simulation Parameters
num_hours = 20000  # Number of simulated one-hour periods
n_transactions = 50  # Transactions examined per hour
p_flag = 0.04  # Probability of a transaction being flagged

# 1. Simulate the fraud-detection system for 20,000 hours
flagged_per_hour = np.random.binomial(
    n=n_transactions, p=p_flag, size=num_hours
)

print("\n\n=== Problem Set 2 Results ===")
print(f"Total simulated hours: {num_hours}")
print(f"First 10 simulated hour results (flagged count): {flagged_per_hour[:10]}")
print(f"Average flagged transactions per hour: {np.mean(flagged_per_hour):.4f}")
print(f"Max flagged transactions in a single hour: {np.max(flagged_per_hour)}")