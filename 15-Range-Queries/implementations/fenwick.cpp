#include <vector>
// 1-based index; add requires 1 <= i <= n, prefix requires 0 <= i <= n.
// O(log n) update and prefix query, O(n) memory.
class Fenwick {
    int n;
    std::vector<long long> bit;
public:
    explicit Fenwick(int size): n(size), bit(n + 1, 0) {}
    void add(int i, long long delta) {
        for (; i <= n; i += i & -i) bit[i] += delta;
    }
    long long prefix(int i) const {
        long long ans = 0;
        for (; i > 0; i -= i & -i) ans += bit[i];
        return ans;
    }
    long long range(int l, int r) const { return prefix(r) - prefix(l-1); }
};
