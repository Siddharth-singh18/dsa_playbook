#include <cstdint>
#include <functional>
// Find the first feasible value in [lo, hi). Return hi if none.
// Preconditions: 0 <= lo <= hi, predicate false...false,true...true.
long long first_true(long long lo, long long hi,
                     const std::function<bool(long long)>& feasible) {
    while (lo < hi) {
        long long mid = lo + (hi - lo) / 2;
        if (feasible(mid)) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
