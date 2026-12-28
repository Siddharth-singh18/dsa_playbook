// LC 322 - Coin Change | Medium
#include <bits/stdc++.h>
using namespace std;

// Valid inputs: positive coin values; 0 <= amount <= 10000.
// Demonstrates the exponential recursion; only run on small examples.
int bruteForce(const vector<int>& coins, int amount) {
    if (amount == 0) return 0;
    int best = INT_MAX;
    for (int c : coins) {
        if (c > amount) continue;
        int sub = bruteForce(coins, amount - c);
        if (sub != -1) best = min(best, 1 + sub);
    }
    return best == INT_MAX ? -1 : best;
}

int memoHelper(const vector<int>& coins, int remaining, vector<int>& memo) {
    if (remaining == 0) return 0;
    if (memo[remaining] != -2) return memo[remaining];
    int best = INT_MAX;
    for (int c : coins) {
        if (c > remaining) continue;
        int sub = memoHelper(coins, remaining - c, memo);
        if (sub != -1) best = min(best, 1 + sub);
    }
    return memo[remaining] = best == INT_MAX ? -1 : best;
}

int memoized(const vector<int>& coins, int amount) {
    vector<int> memo(amount + 1, -2); // -2 unknown, -1 impossible
    return memoHelper(coins, amount, memo);
}

// Judge-compatible class: submit this class on LeetCode (with required headers).
class Solution {
public:
    int coinChange(vector<int>& coins, int amount) {
        const int INF = amount + 1;
        vector<int> dp(amount + 1, INF);
        dp[0] = 0;
        for (int a = 1; a <= amount; ++a) {
            for (int c : coins) {
                if (c <= a && dp[a-c] != INF) {
                    dp[a] = min(dp[a], 1 + dp[a-c]);
                }
            }
        }
        return dp[amount] == INF ? -1 : dp[amount];
    }
};

#ifndef PLAYBOOK_TEST
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, amount;
    if (!(cin >> n >> amount) || n < 0 || n > 10000 ||
        amount < 0 || amount > 10000) {
        cerr << "Invalid n or amount\n";
        return 1;
    }
    vector<int> coins(n);
    for (int& c : coins) {
        if (!(cin >> c) || c <= 0) {
            cerr << "Coin values must be positive integers\n";
            return 1;
        }
    }
    cout << Solution().coinChange(coins, amount) << '\n';
}
#endif
