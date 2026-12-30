# 207. Course Schedule

## 1. Problem Information

| Property | Details |
|---|---|
| Platform | LeetCode |
| Problem ID | 207 |
| Problem Key | lc-207 |
| Difficulty | Medium |
| Topic | Graphs |
| Approach | Kahn's Algorithm |
| Patterns | Topological Sort, BFS, Directed Cycle Detection |
| Data Structures | Queue, Adjacency List, Indegree Array |
| Language | C++ |

**Problem Link:** https://leetcode.com/problems/course-schedule/

---

## 2. Problem Understanding

There are `numCourses` courses numbered from `0` to `numCourses - 1`.

Each prerequisite pair `[a,b]` indicates that course `b` must be completed before course `a`.

Determine whether it is possible to complete all courses.

Return:

- `true` if all courses can be completed.
- `false` if completing all courses is impossible.

Unlike Course Schedule II, this problem does not require returning the actual course ordering.

### Example 1

```text
numCourses = 2
prerequisites = [[1,0]]

Graph: 0 → 1

Output: true
```

Course 0 can be completed first, followed by course 1.

### Example 2

```text
numCourses = 2
prerequisites = [[1,0],[0,1]]

Graph: 0 ⇄ 1

Output: false
```

Both courses depend on each other, creating a circular dependency.

---

## 3. Prerequisites

- Directed Graphs
- Directed Acyclic Graphs
- Breadth First Search
- Topological Sort
- Kahn's Algorithm
- Indegree
- Directed Cycle Detection

---

## 4. Key Observations

### Observation 1: Convert courses into a directed graph

Every course represents a vertex.

Every prerequisite represents a directed edge.

For a prerequisite `[a,b]`, the correct edge is:

```text
b → a
```

Because course `b` must be completed before course `a`.

### Observation 2: A directed cycle prevents course completion

Consider:

```text
0 → 1 → 2 → 0
```

Every course depends on another course in the cycle.

None of these courses can be completed first.

Therefore, completing all courses is impossible.

### Observation 3: A complete topological ordering exists only for a DAG

If the graph is acyclic, all courses can be arranged in a valid dependency order.

If the graph contains a directed cycle, a complete topological ordering cannot exist.

### Observation 4: The actual ordering is unnecessary

The problem only asks whether completing all courses is possible.

Instead of storing the topological ordering in a vector, maintain a counter representing the number of processed courses.

```cpp
int cnt = 0;
```

### Observation 5: Processing all vertices means no directed cycle exists

After applying Kahn's Algorithm:

```cpp
cnt == numCourses
```

indicates that every course has been successfully processed.

Otherwise, a directed cycle exists.

---

## 5. Pattern Recognition

| Problem Clue | Algorithmic Interpretation |
|---|---|
| Courses and prerequisites | Directed Graph |
| One course before another | Dependency ordering |
| Can all tasks be completed? | Topological feasibility |
| Circular dependencies | Directed Cycle Detection |
| Courses without prerequisites | Zero-indegree vertices |
| Count successfully completed courses | Kahn's Algorithm |

### General Recognition Rule

Whenever a problem asks whether all tasks can be completed while satisfying directed dependencies, consider directed cycle detection using Topological Sort.

---

## 6. Brute Force Approach — Generate All Permutations

Generate every possible course ordering.

For each ordering, verify whether all prerequisite relationships are satisfied.

If at least one valid ordering exists, return true.

Otherwise, return false.

### Pseudocode

```text
generate all permutations of courses

for each permutation:

    calculate position of every course

    valid = true

    for each prerequisite [a,b]:

        if position[b] >= position[a]:

            valid = false
            break

    if valid:

        return true

return false
```

### Complexity

- Time Complexity: O(V! × (V + E))
- Auxiliary Space Complexity: O(V)

This approach is impractical because the number of permutations grows factorially.

---

## 7. Optimal Approach — Kahn's Algorithm

### Core Intuition

A course can be completed only when all its prerequisites have been completed.

Maintain an indegree array representing the number of remaining prerequisites for each course.

Initially, courses with zero indegree can be completed immediately.

Whenever a course is completed:

1. Increment the processed course counter.
2. Remove its outgoing dependency edges.
3. Decrement the indegrees of its dependent courses.
4. Insert newly eligible courses into the queue.

Continue until the queue becomes empty.

If the number of processed courses equals the total number of courses, return true.

Otherwise, return false.

### Mental Model

```text
Indegree > 0  → Course is blocked.

Indegree == 0 → Course is eligible.

Complete course → Remove its outgoing dependencies.

Processed count == Total courses → Success.
```

---

## 8. Graph Construction

For every prerequisite pair:

```cpp
for(auto it : prerequisites){

    int a = it[0];
    int b = it[1];

    adj[b].push_back(a);
    indegree[a]++;
}
```

Consider:

```text
prerequisites = [[1,0],[2,0],[3,1],[3,2]]
```

Directed graph:

```text
       0
      / \
     ↓   ↓
     1   2
      \ /
       ↓
       3
```

Adjacency list:

```text
0 : [1,2]
1 : [3]
2 : [3]
3 : []
```

Indegree array:

```text
Course:    0  1  2  3
Indegree:  0  1  1  2
```

Course 0 is initially eligible because it has no prerequisites.

---

## 9. Data Structures Used

### Adjacency List

```cpp
vector<vector<int>> adj(n);
```

Stores the courses that directly depend on each course.

### Indegree Array

```cpp
vector<int> indegree(n, 0);
```

Stores the number of remaining incoming dependency edges.

### Queue

```cpp
queue<int> q;
```

Stores courses whose remaining indegree is zero.

### Processed Counter

```cpp
int cnt = 0;
```

Counts the number of courses successfully processed.

This replaces the answer vector used in Course Schedule II.

---

## 10. Step-by-Step Algorithm

1. Initialize the adjacency list and indegree array.
2. Convert every prerequisite pair `[a,b]` into a directed edge `b → a`.
3. Increment the indegree of course `a`.
4. Insert all zero-indegree courses into the queue.
5. While the queue is not empty:
   - Extract the front course.
   - Remove it from the queue.
   - Decrement the indegree of every outgoing neighbour.
   - Insert neighbours whose indegree becomes zero.
   - Increment the processed course counter.
6. Return whether the processed count equals the total number of courses.

---

## 11. Pseudocode

```text
function canFinish(numCourses, prerequisites):

    n = numCourses

    create adjacency list of size n

    create indegree[n] initialized to zero

    for each prerequisite [a,b]:

        adj[b].push_back(a)

        indegree[a]++

    create empty queue

    count = 0

    for each course i:

        if indegree[i] == 0:

            queue.push(i)

    while queue is not empty:

        node = queue.front()

        queue.pop()

        for each neighbour in adj[node]:

            indegree[neighbour]--

            if indegree[neighbour] == 0:

                queue.push(neighbour)

        count++

    return count == n
```

---

## 12. C++ Implementation

```cpp
class Solution {
public:
    bool canFinish(
        int numCourses,
        vector<vector<int>>& prerequisites
    ) {

        int n = numCourses;

        vector<vector<int>> adj(n);
        vector<int> indegree(n, 0);

        // Construct the dependency graph.
        for(auto it : prerequisites){

            int a = it[0];
            int b = it[1];

            adj[b].push_back(a);
            indegree[a]++;
        }

        queue<int> q;
        int cnt = 0;

        // Insert all courses with no prerequisites.
        for(int i = 0; i < n; i++){

            if(indegree[i] == 0){
                q.push(i);
            }
        }

        // Process eligible courses.
        while(!q.empty()){

            int node = q.front();
            q.pop();

            // Remove outgoing dependencies.
            for(auto it : adj[node]){

                indegree[it]--;

                if(indegree[it] == 0){
                    q.push(it);
                }
            }

            // Count the completed course.
            cnt++;
        }

        // All courses must be processed.
        return cnt == n;
    }
};
```

---

## 13. Detailed Dry Run — Valid DAG

### Input

```text
numCourses = 4

prerequisites = [[1,0],[2,0],[3,1],[3,2]]
```

### Initial State

```text
Indegree: [0,1,1,2]

Queue: [0]

Count: 0
```

### Iteration 1: Process Course 0

Outgoing neighbours: 1 and 2.

```text
indegree[1]: 1 → 0
indegree[2]: 1 → 0
```

Both courses become eligible.

```text
Indegree: [0,0,0,2]

Queue: [1,2]

Count: 1
```

### Iteration 2: Process Course 1

Outgoing neighbour: 3.

```text
indegree[3]: 2 → 1

Queue: [2]

Count: 2
```

Course 3 still has one remaining prerequisite.

### Iteration 3: Process Course 2

```text
indegree[3]: 1 → 0

Queue: [3]

Count: 3
```

Course 3 becomes eligible.

### Iteration 4: Process Course 3

Course 3 has no outgoing neighbours.

```text
Queue: []

Count: 4
```

### Final Validation

```cpp
return cnt == n;
```

```text
4 == 4 → true
```

All courses can be completed.

### Dry Run Summary

| Processed Course | Indegree | Queue | Count |
|---|---|---|---:|
| Initial | [0,1,1,2] | [0] | 0 |
| 0 | [0,0,0,2] | [1,2] | 1 |
| 1 | [0,0,0,1] | [2] | 2 |
| 2 | [0,0,0,0] | [3] | 3 |
| 3 | [0,0,0,0] | [] | 4 |

---

## 14. Detailed Dry Run — Graph with a Partial Cycle

### Input

```text
numCourses = 4

prerequisites = [[1,0],[2,1],[1,2]]
```

Graph:

```text
0 → 1 ⇄ 2

3 (Independent course)
```

Initial state:

```text
Indegree: [0,2,1,0]

Queue: [0,3]

Count: 0
```

### Process Course 0

```text
indegree[1]: 2 → 1

Queue: [3]

Count: 1
```

Course 1 is still blocked.

### Process Course 3

Course 3 has no outgoing neighbours.

```text
Queue: []

Count: 2
```

Courses 1 and 2 remain unprocessed because they form a directed cycle.

### Final Validation

```text
cnt = 2

n = 4

2 == 4 → false
```

Final answer:

```cpp
false
```

### Important Learning

An empty queue does not necessarily mean all courses have been completed.

It only means that no more courses are currently eligible.

The final processed-count check determines whether all courses can be completed.

---

## 15. Correctness Explanation

### Invariant

After processing each vertex and its outgoing edges, the indegree of every unprocessed vertex represents its remaining incoming dependencies from unprocessed vertices.

### Claim 1: Every processed course satisfies its prerequisites

A course is inserted into the queue only when its indegree becomes zero.

Therefore, it has no remaining unprocessed prerequisites.

Processing such a course is valid.

### Claim 2: Every course is processed at most once

Each directed edge contributes exactly once to the initial indegree of its destination.

Each edge is removed exactly once when its source vertex is processed.

Consequently, a vertex becomes eligible only once.

Therefore, no course is counted multiple times.

### Claim 3: Every vertex of a DAG is eventually processed

Every non-empty DAG contains at least one zero-indegree vertex.

Removing a zero-indegree vertex and its outgoing edges leaves another DAG.

This process continues until every vertex has been processed.

Therefore, if the graph is acyclic:

```text
cnt == n
```

### Claim 4: An incomplete processed count indicates a directed cycle

If the queue becomes empty while some vertices remain unprocessed, every remaining vertex has at least one incoming edge from the remaining graph.

A finite directed graph with this property must contain a directed cycle.

Therefore:

```text
cnt != n
```

indicates that completing all courses is impossible.

### Conclusion

The algorithm returns true exactly when all courses can be completed.

Hence, the algorithm is correct.

---

## 16. Complexity Analysis

Let:

```text
V = Number of courses

E = Number of prerequisite edges
```

### Time Complexity: O(V + E)

| Operation | Complexity |
|---|---|
| Initialize adjacency list and indegree | O(V) |
| Construct directed graph | O(E) |
| Find zero-indegree vertices | O(V) |
| Process vertices through queue | O(V) |
| Process outgoing edges | O(E) |

Overall:

```text
O(V + E)
```

### Auxiliary Space Complexity: O(V + E)

| Data Structure | Space |
|---|---|
| Adjacency list | O(V + E) |
| Indegree array | O(V) |
| Queue | O(V) |
| Processed counter | O(1) |

Overall:

```text
O(V + E)
```

The processed counter avoids storing an additional topological ordering vector.

However, the overall asymptotic space complexity remains unchanged.

---

## 17. Why Is a Visited Array Not Required?

Ordinary BFS uses a visited array to prevent repeated queue insertions.

Kahn's Algorithm uses indegree instead.

Consider a course with three prerequisites:

```text
Initial indegree = 3

3 → 2 → 1 → 0
```

The course enters the queue only when its indegree becomes zero.

Since each incoming edge is processed exactly once, this transition happens only once.

Therefore, a separate visited array is unnecessary.

---

## 18. Course Schedule I vs Course Schedule II

Both problems use the same underlying algorithm.

The difference lies in what the problem asks us to return.

| Feature | Course Schedule I | Course Schedule II |
|---|---|---|
| Problem ID | 207 | 210 |
| Objective | Check feasibility | Return valid ordering |
| Return type | bool | vector<int> |
| Processed vertices | Counter | Answer vector |
| Valid DAG | true | Topological ordering |
| Directed cycle | false | Empty vector |
| Time Complexity | O(V + E) | O(V + E) |
| Auxiliary Space | O(V + E) | O(V + E) |

### Course Schedule II

```cpp
vector<int> ans;

// During processing:
ans.push_back(node);

// Final validation:
if(ans.size() != n){
    return {};
}

return ans;
```

### Course Schedule I

```cpp
int cnt = 0;

// During processing:
cnt++;

// Final validation:
return cnt == n;
```

### Learning

The same algorithm can solve different problems by changing the information maintained during processing and the final return condition.

Do not store information that the problem does not require.

---

## 19. Alternative Approach — DFS with Three-State Cycle Detection

A directed cycle can also be detected using DFS.

Maintain three states for every vertex:

```text
0 → Unvisited

1 → Currently active in recursion

2 → Completely processed
```

If DFS encounters a vertex with state 1, a directed cycle exists.

A simple boolean visited array cannot distinguish between a currently active vertex and a completely processed vertex.

### C++ Implementation

```cpp
class Solution {
public:

    bool hasCycle(
        int u,
        vector<int>& state,
        const vector<vector<int>>& adj
    ){

        state[u] = 1;

        for(int v : adj[u]){

            if(state[v] == 1){
                return true;
            }

            if(state[v] == 0){

                if(hasCycle(v, state, adj)){
                    return true;
                }
            }
        }

        state[u] = 2;

        return false;
    }

    bool canFinish(
        int numCourses,
        vector<vector<int>>& prerequisites
    ){

        vector<vector<int>> adj(numCourses);

        for(const auto& it : prerequisites){
            adj[it[1]].push_back(it[0]);
        }

        vector<int> state(numCourses, 0);

        for(int i = 0; i < numCourses; i++){

            if(state[i] == 0){

                if(hasCycle(i, state, adj)){
                    return false;
                }
            }
        }

        return true;
    }
};
```

### Complexity

- Time Complexity: O(V + E)
- Auxiliary Space Complexity: O(V + E), including graph construction.

### Comparison

| Feature | Kahn's Algorithm | DFS |
|---|---|---|
| Cycle detection | Processed count | Active recursion state |
| Data structure | Queue | Recursion stack |
| State tracking | Indegree | Three-state array |
| Early cycle detection | After queue processing | During traversal |
| Recursion depth risk | No | Yes |

---

## 20. Personal Mistakes and Learnings

### Current Attempt

No specific implementation mistake was reported for this attempt.

The current solution correctly adapts the Kahn's Algorithm implementation from Course Schedule II.

### Learning 1: Reuse patterns instead of memorizing solutions

The previous problem required storing the topological ordering.

This problem requires only determining whether that ordering exists.

Replacing the answer vector with a counter is sufficient.

```cpp
int cnt = 0;
```

### Learning 2: Remember problem-specific return conditions

In my previous Course Schedule II attempt, I initially overlooked the requirement to return an empty vector when a complete ordering was impossible.

The correct condition for that problem was:

```cpp
if(ans.size() != n){
    return {};
}
```

In Course Schedule I, the corresponding condition is:

```cpp
return cnt == n;
```

Always check the required return type and impossible-case behaviour.

### Learning 3: Remember STL container operations

From previous Topological Sort practice, I was confused between `empty()` and `size()`.

For queue processing, prefer:

```cpp
while(!q.empty())
```

The following is also valid:

```cpp
while(q.size() > 0)
```

### Learning 4: Avoid unnecessary copies

Current implementation:

```cpp
for(auto it : prerequisites)
```

An alternative is:

```cpp
for(const auto& it : prerequisites)
```

This avoids copying each prerequisite vector.

Both are logically correct.

### Learning 5: Count processed vertices, not discovered edges

The counter must be incremented once for every course removed from the queue.

```cpp
while(!q.empty()){

    int node = q.front();
    q.pop();

    // Process neighbours.

    cnt++;
}
```

Do not increment the counter inside the neighbour traversal because that would count edges rather than completed courses.

### Learning 6: Test partially cyclic graphs

Testing only a graph in which every vertex belongs to a cycle is insufficient.

Also test graphs containing both independent vertices and cyclic dependencies.

This verifies that a partial traversal is correctly rejected.

---

## 21. Edge Cases

| Input | Expected Output |
|---|---|
| One course without prerequisites | true |
| Multiple courses without prerequisites | true |
| Linear dependency chain | true |
| Disconnected DAG | true |
| Multiple independent courses | true |
| Complete directed cycle | false |
| Partial cycle with independent courses | false |
| Self-loop, if permitted | false |
| Multiple prerequisites for one course | Depends on whether a cycle exists |

---

## 22. Reusable Directed Cycle Detection Template

Use this template whenever a problem asks whether a directed graph contains a cycle.

```cpp
bool hasDirectedCycle(
    const vector<vector<int>>& adj
){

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

        int u = q.front();
        q.pop();

        processed++;

        for(int v : adj[u]){

            if(--indegree[v] == 0){
                q.push(v);
            }
        }
    }

    return processed != n;
}
```

### Important Distinction

For cycle detection:

```cpp
return processed != n;
```

For checking whether all tasks can be completed:

```cpp
return processed == n;
```

These conditions are logical opposites.

---

## 23. Real-World Applications

- University prerequisite validation.
- Software dependency management.
- Detecting circular package dependencies.
- Build system validation.
- Workflow scheduling.
- Data pipeline validation.
- Machine learning pipeline dependency checks.
- Detecting circular dependencies between tasks.

---

## 24. Related Problems

| Problem | Pattern |
|---|---|
| GFG Topological Sort — DFS | Reverse Finishing Order |
| GFG Topological Sort — Kahn's Algorithm | Indegree, BFS |
| LC 210 — Course Schedule II | Dependency Ordering |
| LC 802 — Find Eventual Safe States | Reverse Graph, Cycle Detection |
| LC 2115 — Find All Possible Recipes | Dependency Resolution |
| LC 2050 — Parallel Courses III | Topological Sort, DP |
| LC 1857 — Largest Color Value in a Directed Graph | Topological Sort, DP |
| GFG Alien Dictionary | Graph Construction, Topological Sort |

---

## 25. Interview Questions

### Why is Course Schedule a graph problem?

Courses represent vertices, and prerequisite relationships represent directed edges.

### What makes completing all courses impossible?

A directed cycle creates circular dependencies.

### Why does Kahn's Algorithm detect directed cycles?

Vertices in a cycle cannot all become eligible because each has an unresolved incoming dependency.

Therefore, fewer than V vertices are processed.

### Why use a counter instead of an answer vector?

The problem requires only a boolean result, not the actual ordering.

### Can DFS solve this problem?

Yes. DFS with three-state tracking can detect directed cycles in O(V + E) time.

### Is a visited array required in Kahn's Algorithm?

No. The zero-indegree transition prevents duplicate queue insertions.

---

## 26. Revision Checklist

- [ ] Convert prerequisite pairs into directed edges.
- [ ] Remember that [a,b] means b → a.
- [ ] Construct the adjacency list independently.
- [ ] Calculate indegrees correctly.
- [ ] Insert all zero-indegree vertices.
- [ ] Explain why a visited array is unnecessary.
- [ ] Implement Kahn's Algorithm without notes.
- [ ] Increment the counter once per processed vertex.
- [ ] Explain why an empty queue does not guarantee success.
- [ ] Remember the final condition cnt == n.
- [ ] Explain the difference between Course Schedule I and II.
- [ ] Detect cycles using three-state DFS.
- [ ] Test disconnected and partially cyclic graphs.
- [ ] Explain time and auxiliary space complexity.
- [ ] Solve Find Eventual Safe States independently.

---

## 27. Quick Revision Summary

**Pattern:** Topological Sort, Kahn's Algorithm, Directed Cycle Detection.

**Graph Construction:** [a,b] becomes b → a.

**Core Idea:** Process courses with zero remaining prerequisites.

**Data Structures:** Adjacency list, indegree array, queue and processed counter.

**Visited Array:** Not required.

**Time Complexity:** O(V + E).

**Auxiliary Space Complexity:** O(V + E).

**Final Condition:**

```cpp
return cnt == n;
```

**Personal Learning:** Reuse the same algorithm while adapting the maintained state and return value to the problem requirements.

### Mental Template

```text
Construct Graph
       ↓
Calculate Indegrees
       ↓
Push Zero-Indegree Vertices
       ↓
Process Eligible Vertices
       ↓
Remove Outgoing Dependencies
       ↓
Count Processed Vertices
       ↓
Compare Count with Total Vertices
```

**Main Takeaway:** All courses can be completed if and only if the directed dependency graph is acyclic.

---

# Approach 2 — DFS with Three-Color Method

## 1. Approach Overview

| Property | Details |
|---|---|
| Algorithm | Depth First Search |
| Pattern | Directed Cycle Detection |
| Technique | Three-Color Method |
| Data Structures | Adjacency List, State Array, Recursion Stack |
| Time Complexity | O(V + E) |
| Auxiliary Space Complexity | O(V + E) |

## 2. Core Intuition

The courses can be completed if and only if the directed dependency graph does not contain a cycle.

Instead of using Kahn's Algorithm to check whether every vertex can be processed, we can directly detect directed cycles using DFS.

During DFS, if we encounter a vertex that is already present in the current recursion path, a directed cycle exists.

However, encountering a previously visited vertex does not always indicate a cycle.

Therefore, we need to distinguish between vertices that are currently being explored and vertices whose exploration has already finished.

## 3. Why Boolean Visited Array Is Insufficient

Consider the following directed acyclic graph:

```text
       0
      / \
     ↓   ↓
     1   2
      \ /
       ↓
       3
```

Suppose DFS explores:

```text
0 → 1 → 3
```

After completing this branch, DFS explores:

```text
0 → 2 → 3
```

Vertex 3 has already been visited.

However, this does not indicate a cycle because vertex 3 is no longer active in the current recursion path.

A boolean visited array cannot distinguish between these two situations.

Therefore, we use three different states.

## 4. Three-Color Method

| State | Color | Meaning |
|---|---|---|
| 0 | White | Unvisited |
| 1 | Gray | Currently active in DFS recursion |
| 2 | Black | Completely processed |

The normal state transition is:

```text
0 → 1 → 2

Unvisited → Active → Completed
```

### State 0 — Unvisited

The vertex has not been explored yet.

Start DFS from this vertex.

### State 1 — Currently Active

The vertex is present in the current recursion path.

If an outgoing edge leads to a vertex with state 1, a directed cycle exists.

```cpp
if(vis[v] == 1){
    return true;
}
```

### State 2 — Completely Processed

The vertex and all its outgoing neighbours have already been explored successfully.

Encountering such a vertex does not indicate a cycle.

No additional DFS call is required.

## 5. Key Observations

- A directed cycle creates circular course dependencies.
- A back edge to an active vertex indicates a directed cycle.
- An edge to a completely processed vertex does not indicate a cycle.
- Every unvisited vertex must be explored because the graph may be disconnected.
- The recursive cycle detection result must be propagated to parent calls.
- An explicit stack is unnecessary because the problem does not require returning a topological ordering.
- The internal recursion stack is still used by DFS.

## 6. Pattern Recognition

| Problem Clue | Interpretation |
|---|---|
| Can all courses be completed? | Check whether the graph is acyclic |
| Prerequisite relationships | Directed edges |
| Circular dependencies | Directed cycle |
| Encountering an active vertex | Back edge |
| Distinguishing active and completed vertices | Three-Color Method |
| Boolean result required | No ordering vector or explicit stack needed |

## 7. Understanding the DFS Return Value

The DFS helper function answers the following question:

**Does the current DFS exploration detect a directed cycle?**

```text
dfs() returns true  → Cycle detected.

dfs() returns false → No cycle detected.
```

However, the main function answers a different question:

**Can all courses be completed?**

```text
canFinish() returns true  → All courses can be completed.

canFinish() returns false → A directed cycle exists.
```

Therefore, the return values have opposite meanings.

```cpp
if(dfs(i, vis, adj)){
    return false;
}
```

If DFS detects a cycle, completing all courses is impossible.

## 8. Step-by-Step Algorithm

1. Create an adjacency list containing `numCourses` vertices.
2. Convert every prerequisite `[a,b]` into a directed edge `b → a`.
3. Initialize the state array with zero.
4. Iterate over every vertex.
5. If the current vertex is unvisited, start DFS.
6. Inside DFS, mark the current vertex as active using state 1.
7. Traverse every outgoing neighbour:
   - If its state is 1, return true because a cycle exists.
   - If its state is 0, recursively explore it.
   - If the recursive call detects a cycle, propagate true.
   - If its state is 2, skip it.
8. After exploring every neighbour successfully, mark the current vertex as completely processed using state 2.
9. Return false from DFS if no cycle is detected.
10. If any DFS call detects a cycle, return false from `canFinish()`.
11. If every vertex is explored without detecting a cycle, return true.

## 9. Pseudocode

```text
function dfs(u, state, adj):

    state[u] = 1

    for each neighbour v in adj[u]:

        if state[v] == 1:

            return true

        if state[v] == 0:

            if dfs(v, state, adj):

                return true

    state[u] = 2

    return false


function canFinish(numCourses, prerequisites):

    n = numCourses

    create adjacency list of size n

    for each prerequisite [a,b]:

        adj[b].push_back(a)

    create state array of size n
    initialize all states to 0

    for i from 0 to n-1:

        if state[i] == 0:

            if dfs(i, state, adj):

                return false

    return true
```

## 10. C++ Implementation

```cpp
class Solution {
public:

    bool dfs(
        int u,
        vector<int>& vis,
        vector<vector<int>>& adj
    ){

        // Mark the current vertex as active.
        vis[u] = 1;

        for(auto it : adj[u]){

            // Back edge: directed cycle detected.
            if(vis[it] == 1){
                return true;
            }

            // Explore an unvisited neighbour.
            if(vis[it] == 0){

                if(dfs(it, vis, adj)){
                    return true;
                }
            }
        }

        // Mark the vertex as completely processed.
        vis[u] = 2;

        return false;
    }

    bool canFinish(
        int numCourses,
        vector<vector<int>>& prerequisites
    ){

        int n = numCourses;

        vector<vector<int>> adj(n);

        // Construct the directed dependency graph.
        for(auto it : prerequisites){

            int a = it[0];
            int b = it[1];

            adj[b].push_back(a);
        }

        vector<int> vis(n, 0);

        // Explore every unvisited vertex.
        for(int i = 0; i < n; i++){

            if(vis[i] == 0){

                if(dfs(i, vis, adj)){
                    return false;
                }
            }
        }

        // No directed cycle exists.
        return true;
    }
};
```

## 11. Detailed Dry Run — Valid DAG

### Input

```text
numCourses = 4

prerequisites = [[1,0],[2,0],[3,1],[3,2]]
```

### Graph

```text
       0
      / \
     ↓   ↓
     1   2
      \ /
       ↓
       3
```

### Adjacency List

```text
0 : [1,2]
1 : [3]
2 : [3]
3 : []
```

### Initial State

```text
vis = [0,0,0,0]
```

Start DFS from vertex 0.

| Operation | State Array | Observation |
|---|---|---|
| Enter 0 | [1,0,0,0] | Vertex 0 becomes active |
| Enter 1 | [1,1,0,0] | Vertex 1 becomes active |
| Enter 3 | [1,1,0,1] | Vertex 3 becomes active |
| Finish 3 | [1,1,0,2] | Vertex 3 has no outgoing edges |
| Finish 1 | [1,2,0,2] | Vertex 1 is completed |
| Enter 2 | [1,2,1,2] | Explore second branch |
| Encounter 3 | [1,2,1,2] | State 2, no cycle |
| Finish 2 | [1,2,2,2] | Vertex 2 is completed |
| Finish 0 | [2,2,2,2] | Vertex 0 is completed |

### Important Observation

When vertex 2 encounters vertex 3:

```cpp
vis[3] == 2
```

Vertex 3 is already completely processed.

Therefore, this edge does not indicate a directed cycle.

Every DFS call finishes successfully.

Final answer:

```cpp
true
```

## 12. Detailed Dry Run — Directed Cycle

### Input

```text
numCourses = 3

prerequisites = [[1,0],[2,1],[0,2]]
```

### Graph

```text
0 → 1 → 2
↑       |
└───────┘
```

### Adjacency List

```text
0 : [1]
1 : [2]
2 : [0]
```

### DFS Execution

| Operation | State Array |
|---|---|
| Initial | [0,0,0] |
| Enter 0 | [1,0,0] |
| Enter 1 | [1,1,0] |
| Enter 2 | [1,1,1] |
| Encounter 0 | Cycle detected |

While processing vertex 2, DFS encounters vertex 0.

```cpp
vis[0] == 1
```

Vertex 0 is still active in the current recursion path.

Therefore, a directed cycle exists.

### Recursive Return Propagation

```text
dfs(2) returns true
        ↓
dfs(1) returns true
        ↓
dfs(0) returns true
        ↓
canFinish() returns false
```

Final answer:

```cpp
false
```

## 13. Why Recursive Return Propagation Is Important

Consider the following incorrect implementation:

```cpp
if(vis[it] == 0){
    dfs(it, vis, adj);
}
```

The recursive call may detect a cycle and return true.

However, the parent function ignores that result.

Consequently, a cycle detected deeper in the recursion may not reach the main function.

Correct implementation:

```cpp
if(vis[it] == 0){

    if(dfs(it, vis, adj)){
        return true;
    }
}
```

Whenever a recursive call detects a cycle, every parent call must propagate the result.

This is a reusable concept in recursive search and graph algorithms.

## 14. Why Mark State 2 After the Loop?

```cpp
vis[u] = 2;
```

This statement must execute only after all outgoing neighbours have been explored successfully.

While exploring neighbours, the current vertex must remain in state 1.

Marking the vertex as completed before exploring its neighbours could prevent the algorithm from detecting a back edge.

Correct sequence:

```text
Enter vertex
      ↓
Mark state 1
      ↓
Explore neighbours
      ↓
Detect and propagate cycles
      ↓
Mark state 2
      ↓
Return false
```

## 15. Why an Explicit Stack Is Not Required

Course Schedule II requires returning a valid course ordering.

Therefore, its DFS implementation stores vertices in finishing order:

```cpp
vis[u] = 2;
s.push(u);
```

Course Schedule I only asks whether a directed cycle exists.

Therefore, storing the finishing order is unnecessary.

```cpp
vis[u] = 2;
return false;
```

The three-color array is sufficient for cycle detection.

Note that recursive DFS still uses the internal function call stack.

## 16. Correctness Explanation

### Claim 1: An edge to an active vertex indicates a directed cycle

A vertex with state 1 belongs to the current DFS recursion path.

If the current vertex has an outgoing edge to an active ancestor, that edge closes a directed path.

Therefore, a directed cycle exists.

### Claim 2: Every directed cycle will be detected

DFS explores all reachable vertices and their outgoing edges.

If a directed cycle exists, DFS will eventually encounter an edge leading to a vertex that is still active in the recursion path.

Therefore, the algorithm detects every directed cycle.

### Claim 3: Completed vertices do not cause false cycle detection

A vertex with state 2 has already completed its DFS exploration.

An edge to such a vertex does not close the current recursion path.

Therefore, ignoring completed vertices is correct.

### Claim 4: Disconnected components are handled correctly

The main function starts DFS from every unvisited vertex.

Consequently, cycles in disconnected parts of the graph are also detected.

### Conclusion

The algorithm returns false if a directed cycle exists and true otherwise.

Since completing all courses is possible exactly when the dependency graph is acyclic, the algorithm is correct.

## 17. Complexity Analysis

Let:

```text
V = Number of courses
E = Number of prerequisite edges
```

### Time Complexity: O(V + E)

| Operation | Complexity |
|---|---|
| Initialize adjacency list | O(V) |
| Construct directed edges | O(E) |
| Initialize state array | O(V) |
| DFS vertex processing | O(V) |
| DFS edge processing | O(E) |

Every vertex is explored at most once.

Every outgoing edge is examined at most once.

Overall time complexity:

```text
O(V + E)
```

### Auxiliary Space Complexity: O(V + E)

| Data Structure | Space |
|---|---|
| Constructed adjacency list | O(V + E) |
| Three-color state array | O(V) |
| Recursive call stack | O(V) |

Overall:

```text
O(V + E)
```

Excluding the constructed adjacency list, the additional space complexity is O(V).

The worst-case recursion depth is V for a linear dependency chain.

## 18. Edge Cases

| Case | Expected Result |
|---|---|
| Single course without prerequisites | true |
| Multiple independent courses | true |
| Linear dependency chain | true |
| Diamond-shaped DAG | true |
| Disconnected DAG | true |
| Complete directed cycle | false |
| Cycle in a disconnected component | false |
| Self-loop, if permitted | false |
| Edge to a completed vertex | Not a cycle |

## 19. Personal Mistakes and Learnings

### Current Attempt

No specific implementation mistake was reported for the DFS version of Course Schedule I.

The following are revision learnings from related Topological Sort and Course Schedule problems.

### Learning 1: Boolean Visited Is Insufficient for Directed Cycle Detection

In an earlier Course Schedule II attempt, ordinary DFS with a boolean visited array was used to generate a topological ordering.

The answer size was then checked to detect a cycle.

However, ordinary DFS can visit every vertex even when a directed cycle exists.

Therefore, checking the answer size does not detect cycles in ordinary DFS.

The correct solution is to distinguish active and completed vertices using three states.

### Learning 2: Understand the Meaning of Recursive Return Values

```cpp
dfs() == true
```

means a cycle exists.

But:

```cpp
canFinish() == true
```

means all courses can be completed.

Always define the meaning of a boolean helper function before implementing it.

### Learning 3: Propagate Recursive Results

Incorrect:

```cpp
dfs(it, vis, adj);
```

Correct:

```cpp
if(dfs(it, vis, adj)){
    return true;
}
```

Ignoring recursive return values can lose important information discovered in deeper calls.

### Learning 4: Avoid Unnecessary Data Structures

Course Schedule II requires an ordering, so an explicit stack or finishing-order vector is useful.

Course Schedule I only requires cycle detection.

Therefore, no explicit stack or answer vector is necessary.

### Learning 5: Different Algorithms Have Different Cycle Detection Conditions

Kahn's Algorithm:

```cpp
return cnt == n;
```

Three-Color DFS:

```cpp
if(vis[v] == 1){
    return true;
}
```

These conditions are specific to their respective algorithms.

Do not apply the processed-count condition of Kahn's Algorithm to ordinary DFS.

## 20. Kahn's Algorithm vs Three-Color DFS

| Feature | Kahn's Algorithm | Three-Color DFS |
|---|---|---|
| Traversal | BFS-style | DFS |
| Main data structure | Queue | Recursion stack |
| State tracking | Indegree array | Three-color array |
| Cycle detection | Incomplete processed count | Back edge |
| Cycle detection timing | After queue processing | During DFS |
| Explicit ordering storage | Not required | Not required |
| Time complexity | O(V + E) | O(V + E) |
| Auxiliary space | O(V + E) | O(V + E) |
| Recursion depth risk | No | Yes |

Both approaches are optimal.

Kahn's Algorithm avoids recursive stack depth issues.

Three-color DFS can terminate immediately after detecting a back edge.

## 21. Course Schedule I vs Course Schedule II — DFS

| Feature | LC 207 | LC 210 |
|---|---|---|
| Objective | Check feasibility | Return valid ordering |
| Return type | bool | vector<int> |
| Three-color tracking | Required in this approach | Required in this approach |
| Explicit stack | Not needed | Used in stack-based implementation |
| Cycle detected | Return false | Return empty vector |
| No cycle | Return true | Return topological ordering |

### Course Schedule I

```cpp
if(dfs(i, vis, adj)){
    return false;
}

return true;
```

### Course Schedule II

```cpp
if(dfs(i, vis, s, adj)){
    return {};
}

// Pop the stack into the answer vector.
return ans;
```

The core cycle detection algorithm remains the same.

Only the maintained information and required output change.

## 22. Reusable Three-Color Directed Cycle Detection Template

```cpp
bool dfs(
    int u,
    vector<int>& state,
    const vector<vector<int>>& adj
){

    state[u] = 1;

    for(int v : adj[u]){

        if(state[v] == 1){
            return true;
        }

        if(state[v] == 0){

            if(dfs(v, state, adj)){
                return true;
            }
        }
    }

    state[u] = 2;

    return false;
}

bool hasDirectedCycle(
    const vector<vector<int>>& adj
){

    int n = adj.size();

    vector<int> state(n, 0);

    for(int i = 0; i < n; i++){

        if(state[i] == 0){

            if(dfs(i, state, adj)){
                return true;
            }
        }
    }

    return false;
}
```

For feasibility problems:

```cpp
return !hasDirectedCycle(adj);
```

For direct cycle detection problems:

```cpp
return hasDirectedCycle(adj);
```

## 23. Interview Questions

### Why are three states required?

To distinguish unvisited, currently active and completely processed vertices.

### What is a back edge?

An edge from the current vertex to an active ancestor in the DFS recursion path.

### Does every edge to a visited vertex indicate a cycle?

No. Only an edge to an active vertex indicates a cycle in this directed DFS approach.

### Why is state 2 important?

It prevents repeated exploration of completed vertices and avoids falsely identifying edges to completed vertices as cycles.

### Why is an explicit stack unnecessary?

The problem only requires checking whether a directed cycle exists, not generating a topological ordering.

### Can this algorithm detect cycles in disconnected graphs?

Yes. DFS is initiated from every unvisited vertex.

## 24. Revision Checklist

- [ ] Explain why boolean visited is insufficient.
- [ ] Understand all three vertex states.
- [ ] Identify back edges.
- [ ] Distinguish active and completed vertices.
- [ ] Mark state 1 before exploring neighbours.
- [ ] Mark state 2 after exploring neighbours.
- [ ] Propagate recursive return values.
- [ ] Explore disconnected components.
- [ ] Understand the opposite meanings of dfs() and canFinish().
- [ ] Explain why an explicit stack is unnecessary.
- [ ] Implement three-color DFS without notes.
- [ ] Compare DFS with Kahn's Algorithm.
- [ ] Explain the difference between LC 207 and LC 210.
- [ ] Dry run both a DAG and a cyclic graph.
- [ ] Explain time and auxiliary space complexity.

## 25. Quick Revision Summary

**Pattern:** Directed Cycle Detection.

**Algorithm:** DFS with Three-Color Method.

**Graph Construction:** Prerequisite [a,b] becomes edge b → a.

**Time Complexity:** O(V + E).

**Auxiliary Space Complexity:** O(V + E).

### Mental Template

```text
Construct Directed Graph
          ↓
Initialize State Array
          ↓
Start DFS from Unvisited Vertex
          ↓
Mark Current Vertex Active (1)
          ↓
Explore Outgoing Neighbours
          ↓
State 0 → Recursive DFS
State 1 → Cycle Detected
State 2 → Skip
          ↓
Mark Current Vertex Completed (2)
          ↓
No Cycle → All Courses Can Be Completed
```

**Main Takeaway:** Three-color DFS detects directed cycles by tracking whether a vertex is currently active in the recursion path rather than simply checking whether it has been visited.