# Topological Sort — DFS Approach

## 1. Problem Information

| Property | Details |
|---|---|
| Platform | GeeksforGeeks |
| Problem ID | gfg-topological-sort |
| Difficulty | Medium |
| Topic | Graphs |
| Patterns | DFS, Topological Sort, Postorder Traversal, DAG |
| Data Structures | Stack, Visited Array, Adjacency List |
| Language | C++ |

**Problem Link:** https://www.geeksforgeeks.org/problems/topological-sort/1

---

## 2. Problem Understanding

Given a Directed Acyclic Graph (DAG) represented using an adjacency list, return a valid topological ordering of its vertices.

A topological ordering is a linear ordering of vertices such that for every directed edge `u → v`, vertex `u` appears before vertex `v` in the ordering.

### Example

Consider the following graph:

```text
5 ──────→ 0
│         ↑
↓         │
2         4
│         │
↓         ↓
3 ──────→ 1
```

Edges:

```text
5 → 0
5 → 2
4 → 0
4 → 1
2 → 3
3 → 1
```

One valid topological ordering:

```text
5 4 2 3 1 0
```

Another valid ordering:

```text
4 5 2 3 0 1
```

A graph can have multiple valid topological orderings.

---

## 3. Prerequisites

- Directed Graphs
- Directed Acyclic Graphs (DAG)
- Depth First Search (DFS)
- Recursion
- Stack
- Visited Array
- Adjacency List

---

## 4. Key Observations

### Observation 1: Topological ordering represents dependencies

If there is an edge:

```text
u → v
```

Then `u` must appear before `v` in the final ordering.

This can represent a prerequisite relationship where task `u` must be completed before task `v`.

### Observation 2: Topological sorting is possible only for DAGs

Consider a directed cycle:

```text
A → B → C → A
```

The dependencies require:

- A before B.
- B before C.
- C before A.

These conditions cannot all be satisfied.

Therefore, a directed graph containing a cycle does not have a valid topological ordering.

### Observation 3: DFS explores descendants before completing the current node

During DFS, all unvisited neighbours of a vertex are recursively explored before the current function call finishes.

This finishing order can be used to construct a topological ordering.

### Observation 4: Reverse DFS finishing order gives topological ordering

If we insert a vertex into a stack after exploring all its neighbours, the stack reverses the DFS finishing order.

Popping elements from the stack produces a valid topological ordering for a DAG.

### Observation 5: The graph may be disconnected

Starting DFS from a single vertex may not visit every vertex.

Therefore, we must iterate over all vertices and start DFS whenever an unvisited vertex is encountered.

---

## 5. Pattern Recognition

| Problem Clue | Algorithmic Interpretation |
|---|---|
| Directed graph | Direction of dependencies matters |
| Prerequisites | Dependency ordering |
| Task scheduling | Topological Sort |
| Vertex must appear before another | Directed ordering constraint |
| Directed Acyclic Graph | Topological ordering is possible |
| Processing descendants first | DFS postorder |
| Reversing finishing order | Stack or reversed vector |

### General Recognition Rule

Whenever a problem involves ordering tasks, courses, jobs, modules or events according to directed dependencies, consider Topological Sort.

---

## 6. Brute Force Approach — Generate All Permutations

### Intuition

Generate every possible ordering of the vertices and check whether each ordering satisfies all directed edges.

For every edge `u → v`, verify that the position of `u` is smaller than the position of `v`.

### Pseudocode

```text
generate all permutations of vertices

for each permutation:

    calculate the position of every vertex

    valid = true

    for each directed edge u → v:

        if position[u] >= position[v]:

            valid = false
            break

    if valid:

        return permutation
```

### Complexity

Let `V` be the number of vertices and `E` be the number of edges.

- Number of permutations: O(V!)
- Validation of each permutation: O(V + E)
- Time Complexity: O(V! × (V + E))
- Auxiliary Space Complexity: O(V), if permutations are generated one at a time.

This approach is impractical for large graphs.

---

## 7. Optimal Approach — DFS with Stack

### Core Intuition

Consider the following graph:

```text
0 → 1 → 2 → 3
```

If DFS starts from vertex `0`, the recursive calls occur in the following order:

```text
dfs(0)
    dfs(1)
        dfs(2)
            dfs(3)
```

Vertex `3` has no outgoing neighbours, so its DFS finishes first.

While returning from recursion, insert each vertex into the stack.

```text
Push 3
Push 2
Push 1
Push 0
```

Final stack:

```text
TOP
┌───┐
│ 0 │
├───┤
│ 1 │
├───┤
│ 2 │
├───┤
│ 3 │
└───┘
BOTTOM
```

Popping the stack gives:

```text
0 1 2 3
```

This satisfies every dependency.

### Why push after DFS?

The most important part of the algorithm is:

```cpp
for(int v : adj[u]){
    if(!vis[v]){
        dfs(v, vis, st, adj);
    }
}

st.push(u);
```

We insert the current vertex only after exploring its outgoing neighbours.

This is called **postorder processing**.

For a DAG, every outgoing neighbour finishes before its predecessor. Reversing this finishing order ensures that predecessors appear before their successors.

### Why not push before DFS?

Consider:

```text
0 → 1 → 2
```

If vertices are pushed before exploring neighbours:

```text
Push 0
Push 1
Push 2
```

Popping the stack gives:

```text
2 1 0
```

This violates the directed dependencies.

Therefore, the position of `st.push(u)` is critical.

---

## 8. Data Structures Used

### Adjacency List

```cpp
vector<vector<int>>& adj
```

Stores all outgoing neighbours of every vertex.

```cpp
adj[u]
```

represents the vertices that can be reached directly from vertex `u`.

### Visited Array

```cpp
vector<bool> vis(n, false);
```

Tracks whether a vertex has already been discovered.

A vertex is marked visited immediately upon entering DFS:

```cpp
vis[u] = true;
```

This prevents repeated DFS calls and duplicate stack entries.

### Stack

```cpp
stack<int> st;
```

Stores vertices in DFS finishing order.

Because a stack follows LIFO (Last In, First Out), popping elements reverses their finishing order.

### Answer Vector

```cpp
vector<int> ans;
```

Stores the final topological ordering obtained by popping elements from the stack.

---

## 9. Step-by-Step Algorithm

### Step 1: Initialize

- Calculate the number of vertices.
- Create a visited array initialized to false.
- Create an empty stack.

### Step 2: Traverse all vertices

For every vertex from `0` to `n - 1`:

- Check whether it is unvisited.
- If unvisited, call DFS.

This ensures that disconnected components are also processed.

### Step 3: Perform DFS

For the current vertex `u`:

1. Mark `u` as visited.
2. Traverse every outgoing neighbour.
3. Recursively visit each unvisited neighbour.
4. After processing all neighbours, push `u` into the stack.

### Step 4: Construct the answer

While the stack is not empty:

- Read its top element.
- Append it to the answer vector.
- Pop the top element.

### Step 5: Return the answer

The resulting vector represents a valid topological ordering of the DAG.

---

## 10. Pseudocode

```text
function DFS(u, visited, stack, adj):

    visited[u] = true

    for each neighbour v in adj[u]:

        if visited[v] == false:

            DFS(v, visited, stack, adj)

    stack.push(u)


function topoSort(adj):

    n = number of vertices

    create visited[n] initialized to false

    create empty stack

    for i from 0 to n-1:

        if visited[i] == false:

            DFS(i, visited, stack, adj)

    create empty answer

    while stack is not empty:

        answer.push_back(stack.top())

        stack.pop()

    return answer
```

---

## 11. C++ Implementation

```cpp
class Solution {
public:

    void dfs(int u,
             vector<bool>& vis,
             stack<int>& st,
             vector<vector<int>>& adj){

        // Mark the current vertex as visited.
        vis[u] = true;

        // Explore all unvisited neighbours.
        for(int v : adj[u]){

            if(!vis[v]){
                dfs(v, vis, st, adj);
            }
        }

        // Push after completing DFS.
        st.push(u);
    }

    vector<int> topoSort(vector<vector<int>>& adj){

        int n = adj.size();

        stack<int> st;

        vector<bool> vis(n, false);

        // Process every connected region
        // of the directed graph.
        for(int i = 0; i < n; i++){

            if(!vis[i]){
                dfs(i, vis, st, adj);
            }
        }

        vector<int> ans;

        // Reverse the DFS finishing order.
        while(!st.empty()){

            ans.push_back(st.top());

            st.pop();
        }

        return ans;
    }
};
```

---

## 12. Detailed Dry Run

### Input Graph

```text
5 → 0
5 → 2
4 → 0
4 → 1
2 → 3
3 → 1
```

Adjacency list:

```text
0 : []
1 : []
2 : [3]
3 : [1]
4 : [0, 1]
5 : [0, 2]
```

Initial visited array:

```text
Vertex:  0 1 2 3 4 5
Visited: F F F F F F
```

Initial stack:

```text
[]
```

All stacks below are represented from bottom to top.

### Iteration 1: Vertex 0

Vertex `0` is unvisited.

```text
dfs(0)
```

It has no outgoing neighbours.

Push `0`.

```text
Stack: [0]
Visited: T F F F F F
```

### Iteration 2: Vertex 1

Vertex `1` is unvisited and has no outgoing neighbours.

Push `1`.

```text
Stack: [0, 1]
Visited: T T F F F F
```

### Iteration 3: Vertex 2

Vertex `2` is unvisited.

```text
dfs(2)
    dfs(3)
```

Vertex `3` has neighbour `1`, but vertex `1` is already visited.

Therefore, skip vertex `1`.

DFS of vertex `3` finishes.

```text
Push 3
Stack: [0, 1, 3]
```

Return to vertex `2`.

```text
Push 2
Stack: [0, 1, 3, 2]
```

Visited array:

```text
T T T T F F
```

### Iteration 4: Vertex 3

Vertex `3` is already visited.

Skip it.

### Iteration 5: Vertex 4

Vertex `4` is unvisited.

Its neighbours are `0` and `1`.

Both are already visited.

Push `4`.

```text
Stack: [0, 1, 3, 2, 4]
Visited: T T T T T F
```

### Iteration 6: Vertex 5

Vertex `5` is unvisited.

Its neighbours are `0` and `2`.

Both are already visited.

Push `5`.

```text
Stack: [0, 1, 3, 2, 4, 5]
Visited: T T T T T T
```

### Final Stack

```text
TOP
┌───┐
│ 5 │
├───┤
│ 4 │
├───┤
│ 2 │
├───┤
│ 3 │
├───┤
│ 1 │
├───┤
│ 0 │
└───┘
BOTTOM
```

### Constructing the Answer

| Operation | Answer |
|---|---|
| Pop 5 | [5] |
| Pop 4 | [5, 4] |
| Pop 2 | [5, 4, 2] |
| Pop 3 | [5, 4, 2, 3] |
| Pop 1 | [5, 4, 2, 3, 1] |
| Pop 0 | [5, 4, 2, 3, 1, 0] |

Final answer:

```text
5 4 2 3 1 0
```

Every directed edge satisfies the required ordering.

---

## 13. Correctness Explanation

### Claim 1: Every vertex is visited exactly once

A vertex is marked visited immediately when its DFS begins.

Before every recursive DFS call, we check whether the neighbour is unvisited.

The outer loop also checks whether each vertex is unvisited.

Therefore, every vertex is processed exactly once and inserted into the stack exactly once.

### Claim 2: For every edge u → v, vertex v finishes before vertex u

Consider an arbitrary directed edge `u → v`.

There are three possible states of vertex `v` when this edge is explored.

**Case 1: Vertex v is unvisited**

DFS recursively explores `v`.

The DFS call for `v` must finish before the DFS call for `u` can finish.

Therefore, `v` is pushed before `u`.

**Case 2: Vertex v has already finished**

Vertex `v` is already present in the stack.

Vertex `u` will be pushed later.

Therefore, `v` finishes before `u`.

**Case 3: Vertex v is currently active in the recursion stack**

This would indicate a back edge and a directed cycle.

However, the input graph is guaranteed to be a DAG, so this case cannot occur.

### Claim 3: Reversing the finishing order satisfies every dependency

Since `v` finishes before `u` for every directed edge `u → v`, reversing the finishing order places `u` before `v`.

The stack performs this reversal automatically.

### Conclusion

Every vertex appears exactly once, and every directed edge satisfies the required ordering.

Therefore, the algorithm produces a valid topological ordering of the DAG.

---

## 14. Complexity Analysis

Let:

```text
V = Number of vertices
E = Number of directed edges
```

### Time Complexity: O(V + E)

Outer loop:

```text
O(V)
```

DFS visits every vertex once:

```text
O(V)
```

Every directed edge is examined once through the adjacency list:

```text
O(E)
```

Stack insertion and removal for all vertices:

```text
O(V)
```

Total:

```text
O(V) + O(V + E) + O(V)

= O(V + E)
```

### Auxiliary Space Complexity: O(V)

Visited array:

```text
O(V)
```

Explicit stack:

```text
O(V)
```

Recursive call stack in the worst case:

```text
O(V)
```

Answer vector:

```text
O(V)
```

Overall auxiliary space:

```text
O(V)
```

The input adjacency list occupies O(V + E) space but is not counted as additional auxiliary space.

---

## 15. Edge Cases

| Graph | Expected Behaviour |
|---|---|
| Single vertex | Return that vertex |
| No edges | Any permutation is valid |
| Linear chain | Vertices appear in dependency order |
| Multiple disconnected components | All vertices must be included |
| Multiple incoming edges | No duplicate processing |
| Multiple outgoing edges | All neighbours must be explored |
| Multiple valid orderings | Any valid ordering is acceptable |
| Directed cycle | No valid topological ordering exists |

The current implementation assumes that the graph is a DAG. It does not explicitly detect directed cycles.

---

## 16. Mistakes and Personal Learnings

### Mistake 1: Forgetting to check the visited array

During implementation, I forgot to check whether a vertex had already been visited in some places.

There are two important locations where the visited condition is necessary.

#### Location 1: Inside DFS

Incorrect:

```cpp
for(int v : adj[u]){
    dfs(v, vis, st, adj);
}
```

Correct:

```cpp
for(int v : adj[u]){
    if(!vis[v]){
        dfs(v, vis, st, adj);
    }
}
```

Consider the following graph:

```text
    0
   / \
  ↓   ↓
  1   2
   \ /
    ↓
    3
```

Vertex `3` can be reached through both vertex `1` and vertex `2`.

Without checking the visited array, DFS would process vertex `3` multiple times and insert duplicate entries into the stack.

#### Location 2: In the outer traversal

Incorrect:

```cpp
for(int i = 0; i < n; i++){
    dfs(i, vis, st, adj);
}
```

Correct:

```cpp
for(int i = 0; i < n; i++){
    if(!vis[i]){
        dfs(i, vis, st, adj);
    }
}
```

Even if a vertex has already been visited through another DFS call, the outer loop would start DFS from that vertex again without this condition.

This would result in duplicate stack entries.

#### Learning

Whenever I implement graph traversal, I must remember three visited-state operations:

```text
Initialize → Check → Update
```

Initialization:

```cpp
vector<bool> vis(n, false);
```

Check before DFS:

```cpp
if(!vis[v])
```

Update upon entering DFS:

```cpp
vis[u] = true;
```

A visited array is useful only when it is consistently checked and updated.

---

### Mistake 2: Confusion between stack.empty() and stack.size()

I was confused about which stack function to use while extracting elements.

#### stack.empty()

```cpp
st.empty()
```

Returns a boolean value.

```text
true  → Stack contains no elements.
false → Stack contains at least one element.
```

To continue processing while the stack contains elements:

```cpp
while(!st.empty()){
    ans.push_back(st.top());
    st.pop();
}
```

#### stack.size()

```cpp
st.size()
```

Returns the number of elements currently present in the stack.

Example:

```cpp
stack<int> st;

st.push(10);
st.push(20);
st.push(30);
```

Results:

```text
st.size()  = 3
st.empty() = false
```

The following condition is also correct:

```cpp
while(st.size() > 0){
    ans.push_back(st.top());
    st.pop();
}
```

However, `!st.empty()` is generally preferred when the only purpose is to check whether the container contains elements.

#### Common incorrect conditions

```cpp
while(st.empty())
```

This processes the stack only when it is empty, which is incorrect.

```cpp
while(!st.size())
```

This is equivalent to checking whether the stack size is zero, which is also incorrect for extracting elements.

```cpp
while(st.size() >= 0)
```

This condition remains true even when the stack becomes empty.

Calling `top()` or `pop()` on an empty stack results in undefined behaviour.

#### STL Reference Table

| Operation | Purpose | Return Value | Complexity |
|---|---|---|---|
| `st.empty()` | Check whether stack is empty | bool | O(1) |
| `st.size()` | Number of elements | size_type | O(1) |
| `st.top()` | Access top element | Reference | O(1) |
| `st.push(x)` | Insert an element | void | O(1)* |
| `st.pop()` | Remove top element | void | O(1)* |

*For the default deque-backed `std::stack`.

#### Learning

Use:

```cpp
while(!st.empty())
```

when processing a stack until all elements are removed.

Use:

```cpp
int count = st.size();
```

when the actual number of elements is required.

Also remember that `pop()` removes an element but does not return it.

Correct:

```cpp
int x = st.top();
st.pop();
```

Incorrect:

```cpp
int x = st.pop();
```

---

## 17. Important Implementation Decisions

### Why pass the stack by reference?

```cpp
stack<int>& st
```

All recursive calls must modify the same stack.

Passing it by value would create separate copies, preventing the final stack from correctly collecting vertices.

### Why pass the visited array by reference?

```cpp
vector<bool>& vis
```

Every DFS call must share the same visited state.

Passing it by value would prevent visited-state changes from being shared across recursive calls.

### Why pass the adjacency list by reference?

```cpp
vector<vector<int>>& adj
```

Passing by reference avoids unnecessary copying of the entire graph.

Since the graph is not modified, it could also be passed as a const reference.

### Why mark visited before exploring neighbours?

```cpp
vis[u] = true;
```

The vertex should be marked as discovered immediately.

This prevents repeated traversal through different incoming paths.

### Why push after exploring neighbours?

```cpp
st.push(u);
```

Topological sorting requires reverse finishing order, not discovery order.

This is the main difference between ordinary DFS traversal and DFS-based Topological Sort.

---

## 18. Alternative Implementation — Vector and Reverse

An explicit stack is not mandatory.

We can directly store vertices in a vector after completing DFS and reverse that vector at the end.

```cpp
class Solution {
public:

    void dfs(int u,
             vector<bool>& vis,
             vector<int>& ans,
             vector<vector<int>>& adj){

        vis[u] = true;

        for(int v : adj[u]){

            if(!vis[v]){
                dfs(v, vis, ans, adj);
            }
        }

        ans.push_back(u);
    }

    vector<int> topoSort(vector<vector<int>>& adj){

        int n = adj.size();

        vector<bool> vis(n, false);

        vector<int> ans;

        for(int i = 0; i < n; i++){

            if(!vis[i]){
                dfs(i, vis, ans, adj);
            }
        }

        reverse(ans.begin(), ans.end());

        return ans;
    }
};
```

### Complexity

- Time Complexity: O(V + E)
- Auxiliary Space Complexity: O(V)

This avoids maintaining a separate explicit stack.

Both implementations use the same underlying principle: reverse DFS finishing order.

---

## 19. Alternative Approach — Kahn's Algorithm

Topological Sort can also be performed using BFS and indegrees.

The indegree of a vertex is the number of incoming edges.

### Core Intuition

A vertex with indegree zero has no remaining prerequisites.

It can be processed immediately.

After processing it, remove its contribution to the indegree of its outgoing neighbours.

Whenever a neighbour's indegree becomes zero, it becomes eligible for processing.

### Algorithm

1. Calculate the indegree of every vertex.
2. Insert all vertices with indegree zero into a queue.
3. Remove a vertex from the queue.
4. Add it to the answer.
5. Decrement the indegree of all outgoing neighbours.
6. Insert neighbours whose indegree becomes zero.
7. Repeat until the queue becomes empty.

If the number of processed vertices is smaller than `V`, the graph contains a directed cycle.

### DFS vs Kahn's Algorithm

| Feature | DFS Approach | Kahn's Algorithm |
|---|---|---|
| Main technique | DFS postorder | BFS with indegree |
| Data structure | Stack | Queue |
| Recursion | Required in current implementation | Not required |
| Time complexity | O(V + E) | O(V + E) |
| Auxiliary space | O(V) | O(V) |
| Cycle detection | Requires additional state | Check processed vertex count |
| Dependency scheduling | Supported | Supported |

Kahn's Algorithm is an alternative approach to learn and implement separately.

---

## 20. Reusable DFS Topological Sort Template

```cpp
void dfs(int u,
         vector<bool>& vis,
         vector<int>& order,
         const vector<vector<int>>& adj){

    vis[u] = true;

    for(int v : adj[u]){

        if(!vis[v]){
            dfs(v, vis, order, adj);
        }
    }

    // Postorder processing.
    order.push_back(u);
}

vector<int> topologicalSort(
    const vector<vector<int>>& adj){

    int n = adj.size();

    vector<bool> vis(n, false);

    vector<int> order;

    for(int i = 0; i < n; i++){

        if(!vis[i]){
            dfs(i, vis, order, adj);
        }
    }

    reverse(order.begin(), order.end());

    return order;
}
```

Use this template when the graph is guaranteed to be a DAG.

For arbitrary directed graphs, add cycle detection before returning a topological ordering.

---

## 21. Real-World Applications

- Course prerequisite scheduling.
- Software package dependency resolution.
- Build systems and compilation order.
- Task scheduling.
- Project dependency management.
- Data processing pipelines.
- Workflow orchestration.
- Dependency resolution in AI and ML pipelines.

---

## 22. Related Problems

| Problem | Platform | Pattern |
|---|---|---|
| Topological Sort using BFS | GFG | Kahn's Algorithm |
| Detect Cycle in a Directed Graph | GFG | DFS, Recursion Stack |
| [207. Course Schedule](https://leetcode.com/problems/course-schedule/) | LeetCode | Directed Cycle Detection |
| [210. Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) | LeetCode | Topological Sort |
| [802. Find Eventual Safe States](https://leetcode.com/problems/find-eventual-safe-states/) | LeetCode | Reverse Graph, DFS, Topological Sort |
| [2115. Find All Possible Recipes](https://leetcode.com/problems/find-all-possible-recipes-from-given-supplies/) | LeetCode | Dependency Resolution |
| [1857. Largest Color Value in a Directed Graph](https://leetcode.com/problems/largest-color-value-in-a-directed-graph/) | LeetCode | Topological Sort, DP |
| Alien Dictionary | GFG | Graph Construction, Topological Sort |
| Shortest Path in a DAG | GFG | Topological Sort, Edge Relaxation |

---

## 23. Revision Checklist

- [ ] Explain what a topological ordering is.
- [ ] Explain why Topological Sort requires a DAG.
- [ ] Implement DFS without referring to notes.
- [ ] Remember to check visited inside DFS.
- [ ] Remember to check visited in the outer loop.
- [ ] Mark visited immediately upon entering DFS.
- [ ] Explain why vertices are pushed after DFS.
- [ ] Explain reverse finishing order.
- [ ] Understand stack.empty() and stack.size().
- [ ] Remember that stack.pop() does not return an element.
- [ ] Handle disconnected graphs.
- [ ] Implement the vector and reverse approach.
- [ ] Implement Kahn's Algorithm independently.
- [ ] Learn directed graph cycle detection.
- [ ] Solve Course Schedule independently.

---

## 24. Quick Revision Summary

**Pattern:** DFS, Postorder Traversal, Topological Sort.

**Requirement:** Directed Acyclic Graph.

**Core Idea:** Explore all unvisited neighbours before inserting the current vertex into a stack.

**Visited Rule:** Check before calling DFS and mark immediately upon entering DFS.

**Stack Rule:** Push after completing DFS.

**Answer:** Reverse DFS finishing order.

**Time Complexity:** O(V + E).

**Auxiliary Space Complexity:** O(V).

**Personal Mistakes:**

1. Forgetting visited checks at important locations.
2. Confusion between stack.empty() and stack.size().

**Main Takeaway:** Topological Sort using DFS is essentially DFS postorder followed by reversal.