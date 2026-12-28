# 322. Coin Change

- Difficulty: Medium
- Pattern: Unbounded Knapsack / 1D dynamic programming
- Official question: [LeetCode 322](https://leetcode.com/problems/coin-change/)
- Demo solve method: editorial (illustrative, not your personal history)

## 1. Understand the problem

Positive coin denominations are available in unlimited quantities. Find the minimum number needed to reach a nonnegative target exactly, or return -1 when impossible. Let A be amount, n number of denominations. With A up to 10,000, a state per amount is practical; enumerating every sequence is not.

## 2. Intuition: state kaise banaye?

Suppose remaining amount is 5, choices are 1, 2, 5. If we choose 1, the rest is exactly the same type of problem on amount 4. We do not need to remember which earlier coins we chose: unlimited use means the future choices depend only on the remaining amount.

**State:** f(a) = minimum coins needed to make exactly amount a, or infinity if impossible.

**Base:** f(0) = 0. Positive coin values ensure every recursive call decreases a.

**Decision:** Try each coin c <= a; cost = 1 + f(a-c). Ignore impossible subproblems.

**Recurrence:** f(a) = min over valid c of (1 + f(a-c)), with empty minimum = infinity.

A greedy "choose largest coin" is not safe: for coins [1,3,4], amount 6, greedy uses 4+1+1 (3 coins), optimal uses 3+3 (2 coins).

## 3. Brute force: recursion

```text
f(a):
    if a == 0: return 0
    best = infinity
    for c in coins:
        if c <= a:
            sub = f(a-c)
            if sub is finite:
                best = min(best, 1 + sub)
    return best
```

Partial recursion tree for [1,2,5], amount 5:

```text
f(5)
├── choose 1 → f(4)
│   ├── choose 1 → f(3)  [repeats]
│   └── choose 2 → f(2)  [repeats]
├── choose 2 → f(3)      [repeats]
│   ├── choose 1 → f(2)  [repeats]
│   └── choose 2 → f(1)
└── choose 5 → f(0)      [base]
```

Let D = floor(A / smallest coin). At most D recursive edges on any path, branching at most n. A loose time bound is O(n * (1+n+...+n^D)); for n >= 2 this is O(n^(D+1)). Stack O(D+1). Repeated states cause the explosion.

## 4. Better: memoization

Store f(a) the first time it is computed. Use -2 for uncomputed and -1 for impossible; don't confuse the two.

```text
memo[0..A] = unknown
f(a):
    if a == 0: return 0
    if memo[a] known: return memo[a]
    compute using the recurrence
    memo[a] = best result (or impossible)
    return memo[a]
```

Time O(n*A) for A >= 1: at most A positive states, n choices each. Auxiliary space O(A+1) memo plus O(D+1) recursion stack.

## 5. Iterative tabulation (preferred)

Smaller states are needed first. Fill dp from amount 1 to A. Use A+1 as a sentinel: any valid solution uses at most A coins because all coin values are positive.

```text
dp[0..A] = A + 1
dp[0] = 0
for a from 1 to A:
    for c in coins:
        if c <= a and dp[a-c] != A+1:
            dp[a] = min(dp[a], dp[a-c] + 1)
return -1 if dp[A] == A+1, otherwise dp[A]
```

Time O(n*A + A); O(A) auxiliary space. No recursion stack. The implementation guards unreachable states before adding 1.

## 6. Why it works (induction)

Base dp[0]=0 is optimal. Assume all smaller amounts have correct optimal answers. Any feasible solution of amount a has a last coin c. Removing it leaves amount a-c, whose minimum is already known. Thus its total needs at least 1+dp[a-c] coins. Conversely, appending c to an optimal feasible solution of a-c produces the candidate. Taking the minimum over all possible last coins covers every optimal solution. If no candidate is feasible, a is unreachable. By induction dp[A] is correct.

## 7. Dry run

coins=[1,2,5], amount=11

| a | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| dp[a] | 0 | 1 | 1 | 2 | 2 | 1 | 2 | 2 | 3 | 3 | 2 | 3 |

At a=11: coin 1 gives 1+dp[10]=3; coin 2 gives 1+dp[9]=4; coin 5 gives 1+dp[6]=3. Answer 3 (5+5+1).

## 8. Edge cases

| Coins | Amount | Expected |
|---|---:|---:|
| [1,2,5] | 11 | 3 |
| [2] | 3 | -1 |
| [2] | 0 | 0 |
| [5] | 5 | 1 |
| [1,3,4] | 6 | 2 |
| [9] | 3 | -1 |
| [1] | 10000 | 10000 |

## 9. Common mistakes (replace with your own after attempting)

- Defining the state using both coin index and amount when remaining amount alone suffices for this recurrence.
- Returning 0 for impossible states, which makes impossible choices seem cheap.
- Assuming greedy is correct for arbitrary denominations.
- Forgetting a positive coin can be reused.
- Confusing minimum coins with number of combinations (Coin Change II).
- Calling brute force on huge input; memoization can also hit deep recursion limits.

## 10. Pattern transfer

Clues: minimum cost, seemingly repeated remaining states, unlimited reuse. First define what the state represents; then list decisions and how state decreases.

Related practice: [Coin Change II](https://leetcode.com/problems/coin-change-ii/), [Perfect Squares](https://leetcode.com/problems/perfect-squares/), [Minimum Cost For Tickets](https://leetcode.com/problems/minimum-cost-for-tickets/). Their objectives/states differ: derive each recurrence independently.

## 11. Run and submit

Local format: n amount followed by n denominations. Compile from repo root:

```bash
mkdir -p build
g++ -std=c++17 -Wall -Wextra -O2 10-Dynamic-Programming/problems/0322-Coin-Change/solution.cpp -o build/coin
printf '3 11\n1 2 5\n' | ./build/coin
```

Expected 3. For LeetCode use only the Solution class with standard headers/usings as needed. Brute and memo functions are retained for learning, not called by the standalone program.

## 12. Your revision notes

Try deriving f(a), the recurrence and sentinel without looking. Write down what you actually recall; then use the revise CLI.
