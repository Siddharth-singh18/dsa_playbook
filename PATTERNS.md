# Pattern recognition guide

Clues are hypotheses, not rules. Always verify constraints and correctness.

| Pattern | Signals | Caution / starter implementation |
|---|---|---|
| Two pointers | Sorted pairs, palindrome, in-place partition | Need a valid pointer movement rule |
| Sliding window | Contiguous subarray / substring | Variable sum windows may fail with negative numbers |
| Prefix sum | Range queries, subarray sum | For arbitrary signs use prefix + map where applicable |
| Binary search | Sorted data, monotone feasibility | [First true](03-Binary-Search/implementations/first_true.cpp); prove monotonicity |
| Fast/slow pointers | Cycle, middle of linked list | Guard null pointers |
| Monotonic stack | Next greater/smaller | Decide strict vs non-strict; [next greater](05-Stack-and-Queue/implementations/next_greater.cpp) |
| BFS | Minimum hops with equal edge weights | [BFS distances](09-Graphs/implementations/bfs.cpp) |
| DFS | Explore component / paths / subtree | Recursion depth may be large |
| Topological sort | Prerequisites, dependency ordering | DAG required; detect cycles |
| Dijkstra | Shortest paths, nonnegative edges | [Dijkstra](09-Graphs/implementations/dijkstra.cpp); not negative edges |
| DSU | Merge sets, undirected connectivity | [DSU](09-Graphs/implementations/dsu.cpp); not a general deletions structure |
| Backtracking | Enumerate valid configurations | Exponential possibilities; undo changes |
| Tree DFS | Height, subtree aggregate, path info | [Height](07-Trees/implementations/height.cpp) |
| Heap | Top K / repeatedly smallest | Heap is not a fully sorted sequence |
| Dynamic programming | Repeated states + composable optimal substructure | [Coin Change](10-Dynamic-Programming/problems/0322-Coin-Change/solution.md) |
| Greedy | Irrevocable local choice | Proof required, not intuition alone |
| Trie | Prefix queries, dictionary | Memory vs alphabet size |
| Bitmask | Small subset state, flags | Exponential in number of bits |
| Range queries | Many queries and updates | [Fenwick tree](15-Range-Queries/implementations/fenwick.cpp) for additive sums |

## My pattern entry template

- Signal(s):
- State / invariant:
- Standard pseudocode:
- Correctness:
- Edge cases / counterexamples:
- Related questions (relative solution.md links):

## Interview thought process
1. Clarify input, output and constraints.
2. Give straightforward solution and complexity.
3. Identify bottleneck and useful properties.
4. Derive the alternative, explain invariant/recurrence.
5. Code, dry run, check corner cases and analyze complexity.
