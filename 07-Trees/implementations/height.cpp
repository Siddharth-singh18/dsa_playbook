#include <algorithm>
struct TreeNode {
    int val;
    TreeNode* left = nullptr;
    TreeNode* right = nullptr;
};
// Height measured in nodes; empty tree = 0. O(n) time, O(h) stack.
int height(const TreeNode* root) {
    if (!root) return 0;
    return 1 + std::max(height(root->left), height(root->right));
}
