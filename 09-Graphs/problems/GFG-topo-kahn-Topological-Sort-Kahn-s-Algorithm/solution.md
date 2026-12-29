# Topological Sort — Kahn's Algorithm (BFS)

## 1. Problem Information

| Property | Details |
|---|---|
| Platform | GeeksforGeeks |
| Problem ID | gfg-topo-kahn |
| Difficulty | Medium |
| Topic | Graphs |
| Approach | Kahn's Algorithm |
| Patterns | BFS, Topological Sort, Indegree, DAG |
| Data Structures | Queue, Adjacency List, Vector |
| Language | C++ |

**Problem Link:** https://www.geeksforgeeks.org/problems/topological-sort/1

---

## 2. Problem Understanding

Given a Directed Acyclic Graph (DAG) represented using an adjacency list, return a valid topological ordering of its vertices.

For every directed edge `u → v`, vertex `u` must appear before vertex `v` in the resulting ordering.

Topological sorting represents the order in which tasks can be completed while satisfying their dependencies.

For example:

```
0 → 1 → 2 → 3
```

The valid topological ordering is:

```
0 1 2 3
```

A graph may have multiple valid topological orderings.

---

## 3. Prerequisites

- Directed Graphs
- Directed Acyclic Graphs
- Breadth First Search
- Queue
- Adjacency List
- Indegree and Outdegree
- Topological Sort

---

## 4. Understanding Indegree and Outdegree

### Indegree

The indegree of a vertex is the number of directed edges entering that vertex.

### Outdegree

The outdegree of a vertex is the number of directed edges leaving that vertex.

Consider the following graph:

```
0 ──→ 2
      ↑
1 ────┘
      │
      ↓
      3
```

Edges:

```
0 → 2
1 → 2
2 → 3
```

| Vertex | Indegree | Outdegree |
|---|---:|---:|
| 0 | 0 | 1 |
| 1 | 0 | 1 |
| 2 | 2 | 1 |
| 3 | 1 | 0 |

Vertices `0` and `1` have no incoming edges. Therefore, they can be processed immediately.

Vertex `2` must wait until both `0` and `1` have been processed.

Vertex `3` must wait until vertex `2` has been processed.

---

## 5. Key Observations

### Observation 1: A DAG must have at least one zero-indegree vertex

Every non-empty Directed Acyclic Graph contains at least one vertex with indegree zero.

If every vertex had an incoming edge, repeatedly following incoming edges would eventually revisit a vertex, forming a directed cycle.

### Observation 2: Zero indegree represents no remaining prerequisites

A vertex with indegree zero can be safely added to the topological ordering.

All its incoming dependencies have already been satisfied, or it never had any dependencies.

### Observation 3: Processing a vertex removes its outgoing dependencies

When a vertex `u` is processed, all outgoing edges from `u` can conceptually be removed.

For every edge `u → v`:

```cpp
indegree[v]--;
```

This indicates that one prerequisite of vertex `v` has been completed.

### Observation 4: Newly eligible vertices must be added to the queue

Whenever the indegree of a neighbour becomes zero:

```cpp
if(indegree[v] == 0){
    q.push(v);
}
```

The neighbour is ready to be processed.

### Observation 5: A visited array is not required

A vertex is inserted into the queue when its indegree becomes zero.

Each directed edge is processed exactly once, so a vertex reaches zero indegree at most once during processing.

Therefore, a separate visited array is unnecessary.

---

## 6. Pattern Recognition

| Problem Clue | Algorithmic Interpretation |
|---|---|
| Tasks with prerequisites | Topological Sort |
| Directed dependencies | Directed Graph |
| Tasks with no prerequisites | Zero-indegree vertices |
| Removing completed dependencies | Indegree decrement |
| Processing eligible tasks | Queue |
| Detecting circular dependencies | Kahn's Algorithm |
| Finding a valid execution order | Topological Ordering |

### General Recognition Rule

Whenever a problem asks for a valid ordering of tasks based on prerequisites, consider constructing a directed graph and applying Topological Sort.

Kahn's Algorithm is particularly useful when the problem also requires detecting whether completing all tasks is possible.

---

## 7. Brute Force Approach — Generate All Permutations

### Intuition

Generate all possible permutations of the vertices and check whether each permutation satisfies every directed edge.

For every edge `u → v`, verify that `u` appears before `v`.

### Pseudocode

```
generate all permutations of vertices

for each permutation:

    calculate position of each vertex

    valid = true

    for each edge u → v:

        if position[u] >= position[v]:

            valid = false
            break

    if valid:

        return permutation
```

### Complexity

- Time Complexity: O(V! × (V + E))
- Auxiliary Space Complexity: O(V), when generating permutations individually.

This approach is impractical for large graphs.

---

## 8. Optimal Approach — Kahn's Algorithm

### Core Intuition

Instead of exploring the graph recursively, process vertices whose prerequisites have already been satisfied.

Consider:

```
0 → 2
1 → 2
2 → 3
```

Initially:

```
Vertex:    0  1  2  3
Indegree:  0  0  2  1
```

Vertices `0` and `1` are immediately eligible.

Process vertex `0`:

```
indegree[2] = 2 - 1 = 1
```

Vertex `2` still has one remaining prerequisite.

Process vertex `1`:

```
indegree[2] = 1 - 1 = 0
```

Now vertex `2` becomes eligible.

Process vertex `2`:

```
indegree[3] = 1 - 1 = 0
```

Vertex `3` becomes eligible.

Finally, process vertex `3`.

The resulting topological ordering is:

```
0 1 2 3
```

### Mental Model

Think of indegree as the number of unfinished prerequisites.

```
Indegree > 0  → Task must wait.
Indegree == 0 → Task is ready.
```

Completing a task reduces the remaining prerequisites of its dependent tasks.

---

## 9. Data Structures Used

### Adjacency List

```cpp
vector<vector<int>>& adj
```

Stores outgoing neighbours of each vertex.

### Indegree Array

```cpp
vector<int> indegree(n, 0);
```

Stores the number of remaining incoming dependencies for every vertex.

### Queue

```cpp
queue<int> q;
```

Stores vertices that are currently eligible for processing.

### Answer Vector

```cpp
vector<int> ans;
```

Stores vertices in topological order.

Unlike the DFS-based approach, Kahn's Algorithm generates the topological ordering directly. No reversal is required.

---

## 10. Step-by-Step Algorithm

### Step 1: Calculate the indegree of every vertex

Traverse every vertex and its outgoing neighbours.

```cpp
for(int i = 0; i < n; i++){
    for(auto it : adj[i]){
        indegree[it]++;
    }
}
```

For every edge `i → it`, increment the indegree of the destination vertex.

### Step 2: Insert all zero-indegree vertices into the queue

```cpp
for(int i = 0; i < n; i++){
    if(indegree[i] == 0){
        q.push(i);
    }
}
```

These vertices have no remaining prerequisites.

### Step 3: Process the queue

Extract the front vertex:

```cpp
int node = q.front();
q.pop();
```

Add it to the answer:

```cpp
ans.push_back(node);
```

### Step 4: Remove outgoing dependencies

Traverse all outgoing neighbours of the processed vertex.

```cpp
for(auto it : adj[node]){
    indegree[it]--;

    if(indegree[it] == 0){
        q.push(it);
    }
}
```

Each outgoing edge represents a prerequisite that has now been satisfied.

### Step 5: Repeat

Continue processing until the queue becomes empty.

### Step 6: Return the answer

For a DAG, all vertices will be processed, producing a valid topological ordering.

---

## 11. Pseudocode

```
function topoSort(adj):

    n = number of vertices

    create indegree[n] initialized to zero

    for each vertex u:

        for each neighbour v of u:

            indegree[v]++

    create empty queue

    create empty answer

    for each vertex u:

        if indegree[u] == 0:

            queue.push(u)

    while queue is not empty:

        node = queue.front()

        queue.pop()

        answer.push_back(node)

        for each neighbour v of node:

            indegree[v]--

            if indegree[v] == 0:

                queue.push(v)

    return answer
```

---

## 12. C++ Implementation

```cpp
class Solution {
public:

    vector<int> topoSort(vector<vector<int>>& adj) {

        int n = adj.size();

        vector<int> indegree(n, 0);

        // Calculate indegree of every vertex.
        for(int i = 0; i < n; i++){
            for(auto it : adj[i]){
                indegree[it]++;
            }
        }

        queue<int> q;
        vector<int> ans;

        // Insert vertices with no prerequisites.
        for(int i = 0; i < n; i++){
            if(indegree[i] == 0){
                q.push(i);
            }
        }

        // Process eligible vertices.
        while(!q.empty()){

            int node = q.front();
            q.pop();

            ans.push_back(node);

            // Remove outgoing dependencies.
            for(auto it : adj[node]){

                indegree[it]--;

                // Insert newly eligible vertices.
                if(indegree[it] == 0){
                    q.push(it);
                }
            }
        }

        return ans;
    }
};
```

---

## 13. Detailed Dry Run

### Input Graph

```
5 → 0
5 → 2
4 → 0
4 → 1
2 → 3
3 → 1
```

Adjacency list:

```
0 : []
1 : []
2 : [3]
3 : [1]
4 : [0, 1]
5 : [0, 2]
```

### Step 1: Calculate initial indegrees

| Vertex | Incoming Edges | Indegree |
|---|---|---:|
| 0 | 4 → 0, 5 → 0 | 2 |
| 1 | 3 → 1, 4 → 1 | 2 |
| 2 | 5 → 2 | 1 |
| 3 | 2 → 3 | 1 |
| 4 | None | 0 |
| 5 | None | 0 |

Initial state:

```
Indegree: [2, 2, 1, 1, 0, 0]
Queue:    [4, 5]
Answer:   []
```

### Iteration 1: Process vertex 4

Remove vertex `4` from the queue.

```
Answer: [4]
```

Outgoing neighbours: `0` and `1`.

```
indegree[0]: 2 → 1
indegree[1]: 2 → 1
```

Neither neighbour has zero indegree.

```
Indegree: [1, 1, 1, 1, 0, 0]
Queue:    [5]
Answer:   [4]
```

### Iteration 2: Process vertex 5

Outgoing neighbours: `0` and `2`.

```
indegree[0]: 1 → 0
indegree[2]: 1 → 0
```

Both become eligible and are inserted into the queue.

```
Indegree: [0, 1, 0, 1, 0, 0]
Queue:    [0, 2]
Answer:   [4, 5]
```

### Iteration 3: Process vertex 0

Vertex `0` has no outgoing neighbours.

```
Indegree: [0, 1, 0, 1, 0, 0]
Queue:    [2]
Answer:   [4, 5, 0]
```

### Iteration 4: Process vertex 2

Outgoing neighbour: `3`.

```
indegree[3]: 1 → 0
```

Insert vertex `3` into the queue.

```
Indegree: [0, 1, 0, 0, 0, 0]
Queue:    [3]
Answer:   [4, 5, 0, 2]
```

### Iteration 5: Process vertex 3

Outgoing neighbour: `1`.

```
indegree[1]: 1 → 0
```

Insert vertex `1` into the queue.

```
Indegree: [0, 0, 0, 0, 0, 0]
Queue:    [1]
Answer:   [4, 5, 0, 2, 3]
```

### Iteration 6: Process vertex 1

Vertex `1` has no outgoing neighbours.

```
Queue:  []
Answer: [4, 5, 0, 2, 3, 1]
```

### Final Answer

```
4 5 0 2 3 1
```

### Complete Dry Run Table

| Processed Vertex | Queue After Processing | Answer |
|---|---|---|
| Initial | [4, 5] | [] |
| 4 | [5] | [4] |
| 5 | [0, 2] | [4, 5] |
| 0 | [2] | [4, 5, 0] |
| 2 | [3] | [4, 5, 0, 2] |
| 3 | [1] | [4, 5, 0, 2, 3] |
| 1 | [] | [4, 5, 0, 2, 3, 1] |

---

## 14. Correctness Explanation

### Invariant

At every stage of the algorithm, `indegree[v]` represents the number of incoming edges to vertex `v` from vertices that have not yet been processed.

### Claim 1: Every processed vertex is eligible

A vertex is inserted into the queue only when its indegree is zero.

Therefore, it has no remaining unprocessed predecessors.

It can safely be added to the topological ordering.

### Claim 2: Every directed dependency is satisfied

Consider an arbitrary edge `u → v`.

Vertex `v` cannot become eligible until the contribution of this edge has been removed from its indegree.

That contribution is removed only after processing vertex `u`.

Therefore, vertex `u` must appear before vertex `v` in the answer.

### Claim 3: Every vertex in a DAG is eventually processed

After processing a vertex, conceptually remove it and its outgoing edges.

The remaining graph is still a DAG.

Every non-empty DAG contains at least one zero-indegree vertex.

Therefore, processing can continue until all vertices have been removed.

### Conclusion

Every vertex is included exactly once, and every directed dependency is satisfied.

Hence, Kahn's Algorithm produces a valid topological ordering.

---

## 15. Complexity Analysis

Let:

```
V = Number of vertices
E = Number of directed edges
```

### Time Complexity: O(V + E)

Calculating indegrees:

```
O(V + E)
```

Finding initial zero-indegree vertices:

```
O(V)
```

Queue processing:

Each vertex is inserted and removed at most once.

```
O(V)
```

Processing outgoing neighbours:

Every directed edge is examined once during queue processing.

```
O(E)
```

Overall:

```
O(V + E) + O(V) + O(V + E)

= O(V + E)
```

### Auxiliary Space Complexity: O(V)

Indegree array:

```
O(V)
```

Queue:

```
O(V)
```

Answer vector:

```
O(V)
```

Overall:

```
O(V)
```

The input adjacency list requires O(V + E) space but is not counted as auxiliary space.

Unlike recursive DFS, Kahn's Algorithm does not require a recursive call stack.

---

## 16. Why Is a Visited Array Not Required?

In ordinary BFS, a visited array prevents the same vertex from being inserted into the queue multiple times.

However, Kahn's Algorithm uses a different insertion condition.

```cpp
if(indegree[it] == 0){
    q.push(it);
}
```

Consider a vertex with three incoming edges:

```
Initial indegree = 3
```

As its predecessors are processed:

```
3 → 2 → 1 → 0
```

The vertex is inserted into the queue only when its indegree reaches zero.

Since each incoming edge is processed exactly once, the zero transition occurs only once.

Therefore, duplicate queue insertions do not occur in a correctly implemented Kahn's Algorithm.

### Ordinary BFS vs Kahn's Algorithm

| Ordinary BFS | Kahn's Algorithm |
|---|---|
| Starts from selected source vertices | Starts from all zero-indegree vertices |
| Uses a visited array | Uses indegree |
| Processes reachable neighbours | Processes eligible vertices |
| Commonly explores distance levels | Processes dependency order |
| May operate on cyclic graphs | Produces a complete topological order only for DAGs |

---

## 17. Directed Cycle Detection Using Kahn's Algorithm

Consider the graph:

```
0 → 1 → 2 → 0
```

Initial indegrees:

```
[1, 1, 1]
```

There are no zero-indegree vertices.

Therefore:

```
Queue:  []
Answer: []
```

No vertex can be processed because every vertex is waiting for another vertex in the cycle.

For an arbitrary directed graph:

```cpp
if(ans.size() != n){
    // A directed cycle exists.
}
```

### Why does this work?

If the queue becomes empty before all vertices are processed, every remaining vertex has at least one incoming edge from the remaining graph.

Consequently, the remaining graph must contain a directed cycle.

### Cycle Detection Implementation

```cpp
bool hasCycle(vector<vector<int>>& adj){

    int n = adj.size();

    vector<int> indegree(n, 0);

    for(int u = 0; u < n; u++){
        for(int v : adj[u]){
            indegree[v]++;
        }
    }

    queue<int> q;

    for(int i = 0; i < n; i++){
        if(indegree[i] == 0){
            q.push(i);
        }
    }

    int processed = 0;

    while(!q.empty()){

        int node = q.front();
        q.pop();

        processed++;

        for(int v : adj[node]){

            indegree[v]--;

            if(indegree[v] == 0){
                q.push(v);
            }
        }
    }

    return processed != n;
}
```

### Complexity

- Time Complexity: O(V + E)
- Auxiliary Space Complexity: O(V)

The original solution does not explicitly check for cycles because it assumes the input graph is a DAG.

---

## 18. DFS vs Kahn's Algorithm

| Feature | DFS Topological Sort | Kahn's Algorithm |
|---|---|---|
| Traversal | DFS | BFS-style processing |
| Main principle | Reverse finishing order | Zero-indegree processing |
| Data structure | Stack | Queue |
| Visited array | Required | Not required |
| Indegree array | Not required | Required |
| Recursion | Used in recursive implementation | Not required |
| Reverse answer | Required, explicitly or through stack | Not required |
| Cycle detection | Additional recursion-state tracking | Processed vertex count |
| Time complexity | O(V + E) | O(V + E) |
| Auxiliary space | O(V) | O(V) |
| Deep recursion risk | Present | Absent |

### When to prefer Kahn's Algorithm

- When cycle detection is also required.
- When processing tasks based on prerequisites.
- When recursive DFS may cause stack overflow.
- When identifying currently eligible tasks.
- When processing dependencies in batches or levels.

Both algorithms are asymptotically optimal for adjacency-list representations.

---

## 19. Edge Cases

| Input | Expected Behaviour |
|---|---|
| Single vertex | Return that vertex |
| Empty graph | Return an empty vector |
| Graph with no edges | Every vertex is initially eligible |
| Linear dependency chain | Process vertices sequentially |
| Disconnected DAG | Process vertices from every component |
| Multiple zero-indegree vertices | Insert all of them initially |
| Multiple incoming edges | Wait until all prerequisites are satisfied |
| Multiple valid orderings | Any valid ordering is acceptable |
| Directed cycle | Fewer than V vertices are processed |
| Self-loop | Vertex cannot become eligible; cycle exists |

---

## 20. Personal Mistakes and Learnings

### Current Implementation

No specific implementation mistake was reported for this attempt.

The following points are revision reminders and potential pitfalls, not mistakes necessarily made during this solution.

### Learning 1: Increment the destination vertex's indegree

For an edge `u → v`:

```cpp
indegree[v]++;
```

Do not increment `indegree[u]`.

Indegree counts incoming edges, not outgoing edges.

### Learning 2: Insert all initial zero-indegree vertices

Incorrect:

```cpp
q.push(0);
```

Correct:

```cpp
for(int i = 0; i < n; i++){
    if(indegree[i] == 0){
        q.push(i);
    }
}
```

The graph may have multiple starting vertices or disconnected components.

### Learning 3: Decrement before checking

Correct:

```cpp
indegree[v]--;

if(indegree[v] == 0){
    q.push(v);
}
```

The vertex becomes eligible after removing the current dependency.

### Learning 4: Do not insert neighbours unconditionally

Incorrect:

```cpp
for(int v : adj[node]){
    q.push(v);
}
```

This ignores prerequisite constraints and may introduce duplicate vertices.

### Learning 5: Remember the STL queue condition

From my previous Topological Sort practice, I was confused between `empty()` and `size()`.

Both conditions are valid:

```cpp
while(!q.empty())
```

```cpp
while(q.size() > 0)
```

Prefer `!q.empty()` when checking whether elements remain.

### Learning 6: Queue access and removal are separate operations

```cpp
int node = q.front();
q.pop();
```

`q.front()` accesses the first element.

`q.pop()` removes the first element and does not return it.

### Learning 7: Do not reverse the answer

DFS requires reverse finishing order.

Kahn's Algorithm directly produces the correct dependency order.

### Learning 8: Always remember cycle detection

For an arbitrary directed graph:

```cpp
ans.size() == n
```

means a complete topological ordering exists.

```cpp
ans.size() != n
```

means the graph contains a directed cycle.

---

## 21. Reusable Kahn's Algorithm Template

```cpp
vector<int> kahnTopoSort(
    const vector<vector<int>>& adj){

    int n = adj.size();

    vector<int> indegree(n, 0);
    vector<int> order;
    queue<int> q;

    for(int u = 0; u < n; u++){
        for(int v : adj[u]){
            indegree[v]++;
        }
    }

    for(int u = 0; u < n; u++){
        if(indegree[u] == 0){
            q.push(u);
        }
    }

    while(!q.empty()){

        int u = q.front();
        q.pop();

        order.push_back(u);

        for(int v : adj[u]){
            if(--indegree[v] == 0){
                q.push(v);
            }
        }
    }

    // No complete topological ordering exists.
    if(order.size() != n){
        return {};
    }

    return order;
}
```

For problems where an empty graph is valid, use a separate boolean status if it is necessary to distinguish an empty valid ordering from a cycle.

---

## 22. Advanced Variation — Lexicographically Smallest Topological Sort

A normal queue produces a valid topological ordering, but not necessarily the lexicographically smallest one.

To obtain the lexicographically smallest ordering, replace the queue with a min-heap.

```cpp
priority_queue<
    int,
    vector<int>,
    greater<int>
> pq;
```

Always process the smallest currently eligible vertex.

Replace:

```cpp
q.front()
```

with:

```cpp
pq.top()
```

### Complexity

- Time Complexity: O(E + V log V)
- Auxiliary Space Complexity: O(V)

This variation is useful when a problem explicitly requires the smallest possible valid ordering.

---

## 23. Real-World Applications

- Course prerequisite scheduling.
- Software package dependency resolution.
- Build and compilation systems.
- Task scheduling.
- Workflow orchestration.
- CI/CD dependency pipelines.
- Data engineering pipelines.
- Machine learning pipeline execution.
- Detecting circular dependencies.
- Scheduling dependent jobs.

For example, an ML pipeline may require the following execution order:

```
Data Collection
      ↓
Data Cleaning
      ↓
Feature Engineering
      ↓
Model Training
      ↓
Model Evaluation
      ↓
Deployment
```

Topological sorting ensures that dependent stages are executed only after their prerequisites have been completed.

---

## 24. Related Problems

| Problem | Platform | Pattern |
|---|---|---|
| Topological Sort using DFS | GFG | DFS Postorder |
| Directed Graph Cycle Detection | GFG | Kahn's Algorithm |
| [207. Course Schedule](https://leetcode.com/problems/course-schedule/) | LeetCode | Cycle Detection |
| [210. Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) | LeetCode | Topological Sort |
| [802. Find Eventual Safe States](https://leetcode.com/problems/find-eventual-safe-states/) | LeetCode | Reverse Graph, Kahn's Algorithm |
| [2115. Find All Possible Recipes](https://leetcode.com/problems/find-all-possible-recipes-from-given-supplies/) | LeetCode | Dependency Resolution |
| [2050. Parallel Courses III](https://leetcode.com/problems/parallel-courses-iii/) | LeetCode | Topological Sort, DP |
| [1857. Largest Color Value in a Directed Graph](https://leetcode.com/problems/largest-color-value-in-a-directed-graph/) | LeetCode | Topological Sort, DP |
| Alien Dictionary | GFG | Graph Construction, Topological Sort |
| Shortest Path in DAG | GFG | Topological Sort, Relaxation |

---

## 25. Interview Questions

### Why is Kahn's Algorithm called a BFS-based algorithm?

It uses a queue to iteratively process eligible vertices and discovers newly eligible vertices by removing outgoing dependencies.

Unlike ordinary BFS, its main purpose is dependency ordering rather than shortest-path traversal.

### Why is a visited array unnecessary?

Each vertex becomes eligible when its indegree reaches zero, which happens at most once during correct processing.

### Can Kahn's Algorithm detect cycles?

Yes. If the number of processed vertices is smaller than the total number of vertices, a directed cycle exists.

### Can there be multiple topological orderings?

Yes. Whenever multiple vertices are eligible simultaneously, different processing choices may produce different valid orderings.

### Is Kahn's Algorithm better than DFS?

Both have O(V + E) time complexity. Kahn's Algorithm avoids recursion and provides convenient cycle detection, while DFS uses reverse finishing order.

### Can Topological Sort be applied to undirected graphs?

Not in its standard form. Topological ordering is defined using directed dependency constraints.

---

## 26. Revision Checklist

- [ ] Explain indegree and outdegree.
- [ ] Explain why every non-empty DAG has a zero-indegree vertex.
- [ ] Calculate indegrees from an adjacency list.
- [ ] Insert all zero-indegree vertices into a queue.
- [ ] Explain why indegrees are decremented.
- [ ] Explain why a visited array is unnecessary.
- [ ] Implement Kahn's Algorithm without notes.
- [ ] Remember queue.front() and queue.pop().
- [ ] Remember the difference between empty() and size().
- [ ] Detect a directed cycle using processed vertex count.
- [ ] Compare DFS and Kahn's Algorithm.
- [ ] Explain time and space complexity.
- [ ] Implement lexicographically smallest topological ordering.
- [ ] Solve Course Schedule independently.
- [ ] Solve Course Schedule II independently.

---

## 27. Quick Revision Summary

**Pattern:** Topological Sort, BFS, Indegree.

**Requirement:** A DAG for a complete topological ordering.

**Core Idea:** Process vertices with zero remaining prerequisites.

**Data Structures:** Queue and indegree array.

**Visited Array:** Not required.

**Cycle Detection:** Processed vertex count is smaller than V.

**Time Complexity:** O(V + E).

**Auxiliary Space Complexity:** O(V).

### Five-Step Mental Template

```
1. Calculate indegrees.
2. Push all zero-indegree vertices.
3. Pop and process a vertex.
4. Decrement neighbours' indegrees.
5. Push neighbours whose indegree becomes zero.
```

**Main Takeaway:** Kahn's Algorithm is dependency-driven processing in which a vertex becomes eligible only after all its predecessors have been processed.