#include <vector>
// For each index return the next strictly greater element's index, or -1.
// O(n) time, O(n) auxiliary space.
std::vector<int> next_greater(const std::vector<int>& a) {
    std::vector<int> ans(a.size(), -1), stack;
    for (int i = 0; i < static_cast<int>(a.size()); ++i) {
        while (!stack.empty() && a[i] > a[stack.back()]) {
            ans[stack.back()] = i;
            stack.pop_back();
        }
        stack.push_back(i);
    }
    return ans;
}
