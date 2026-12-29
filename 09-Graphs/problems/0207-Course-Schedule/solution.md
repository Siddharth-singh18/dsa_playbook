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