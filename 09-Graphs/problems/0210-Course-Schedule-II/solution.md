# 210. Course Schedule II

## 1. Problem Information

| Property | Details |
|---|---|
| Platform | LeetCode |
| Problem ID | 210 |
| Problem Key | lc-210 |
| Difficulty | Medium |
| Topic | Graphs |
| Approach | Kahn's Algorithm |
| Patterns | Topological Sort, BFS, Directed Cycle Detection, Dependency Resolution |
| Data Structures | Queue, Adjacency List, Indegree Array |
| Language | C++ |

**Problem Link:** https://leetcode.com/problems/course-schedule-ii/

---

## 2. Problem Understanding

There are `numCourses` courses numbered from `0` to `numCourses - 1`.

An array `prerequisites` is given, where:

```cpp
prerequisites[i] = [a, b]
```

This means that course `b` must be completed before course `a`.

Return a valid ordering in which all courses can be completed.

If completing all courses is impossible because of circular dependencies, return an empty vector.

If multiple valid orderings exist, return any one of them.

### Example 1

```text
Input:
numCourses = 4
prerequisites = [[1,0],[2,0],[3,1],[3,2]]

Output:
[0,1,2,3]
```

The dependency graph is:

```text
       0
      / \
     ↓   ↓
     1   2
      \ /
       ↓
       3
```

Course `0` must be completed before courses `1` and `2`.

Both courses `1` and `2` must be completed before course `3`.

Another valid answer is:

```text
[0,2,1,3]
```

### Example 2

```text
Input:
numCourses = 2
prerequisites = [[1,0],[0,1]]

Output:
[]
```

Dependency graph:

```text
0 → 1
↑   │
└───┘
```

Both courses depend on each other.

Therefore, completing all courses is impossible.

---

## 3. Prerequisites

- Directed Graphs
- Adjacency List Construction
- Directed Acyclic Graphs
- Breadth First Search
- Topological Sort
- Kahn's Algorithm
- Indegree and Outdegree
- Directed Cycle Detection

---

## 4. Key Observations

### Observation 1: Courses can be represented as graph vertices

Every course represents a vertex.

Every prerequisite represents a directed edge between two vertices.

Therefore, the problem can be converted into a directed graph problem.

### Observation 2: Edge direction is important

For a prerequisite:

```cpp
[a, b]
```

Course `b` must be completed before course `a`.

Therefore, the directed edge must be:

```text
b → a
```

Correct graph construction:

```cpp
adj[b].push_back(a);
indegree[a]++;
```

Reversing this edge would reverse the dependency relationship and could produce an invalid course ordering.

### Observation 3: Indegree represents remaining prerequisites

If a course has indegree `3`, it has three remaining prerequisite edges.

If a course has indegree `0`, it can be completed immediately.

### Observation 4: The problem asks for a topological ordering

For every prerequisite edge `b → a`, course `b` must appear before course `a`.

This is exactly the definition of Topological Sort.

### Observation 5: A directed cycle makes course completion impossible

If courses form a circular dependency, none of the courses in that cycle can satisfy all its prerequisites.

Therefore, a complete topological ordering cannot exist.

### Observation 6: Processing some courses is not sufficient

The problem requires an ordering containing every course.

Even if some courses can be completed, the answer must be an empty vector if any course cannot be completed.

---

## 5. Pattern Recognition

| Problem Clue | Algorithmic Interpretation |
|---|---|
| Courses | Graph vertices |
| Prerequisites | Directed edges |
| Complete one task before another | Dependency ordering |
| Return a valid ordering | Topological Sort |
| No remaining prerequisites | Zero indegree |
| Circular dependencies | Directed cycle |
| Impossible to complete all courses | Incomplete topological ordering |
| Process currently eligible courses | Kahn's Algorithm |

### General Recognition Rule

Whenever a problem involves tasks, courses, jobs or modules that must be completed in a particular dependency order, consider Topological Sort.

If the problem also requires determining whether all tasks can be completed, Kahn's Algorithm provides a convenient way to detect directed cycles.

---

## 6. Brute Force Approach — Generate All Permutations

### Intuition

Generate every possible permutation of the courses.

For each permutation, verify whether every prerequisite course appears before its dependent course.

If a valid permutation exists, return it.

Otherwise, return an empty vector.

### Pseudocode

```text
generate all permutations of courses

for each permutation:

    calculate position of every course

    valid = true

    for each prerequisite [a, b]:

        if position[b] >= position[a]:

            valid = false
            break

    if valid:

        return permutation

return empty vector
```

### Complexity

Let `V` be the number of courses and `E` be the number of prerequisites.

- Time Complexity: O(V! × (V + E))
- Auxiliary Space Complexity: O(V)

This approach is impractical for large inputs because the number of possible permutations grows factorially.

---

## 7. Optimal Approach — Kahn's Algorithm

### Core Intuition

A course can be completed only when all its prerequisites have already been completed.

Instead of trying every possible course ordering, maintain the number of remaining prerequisites for every course using an indegree array.

Initially, courses with zero indegree can be completed immediately.

After completing a course, remove its contribution to the prerequisites of its dependent courses.

Whenever a dependent course's indegree becomes zero, it becomes eligible for completion.

Repeat this process until no more courses can be completed.

Finally, check whether every course has been completed.

### Mental Model

```text
indegree > 0  → Course must wait.

indegree == 0 → Course is ready.

Process course → Unlock dependent courses.
```

### Connection with Previous Problems

This problem is a direct application of Topological Sort using Kahn's Algorithm.

The additional requirements are:

1. Construct the adjacency list from prerequisite pairs.
2. Maintain the correct edge direction.
3. Detect whether a complete topological ordering exists.
4. Return an empty vector if a directed cycle exists.

---

## 8. Graph Construction

Unlike the standard Topological Sort problem, the adjacency list is not directly provided.

We must construct it from the prerequisite array.

```cpp
int n = numCourses;

vector<vector<int>> adj(n);
vector<int> indegree(n, 0);
```

For every prerequisite:

```cpp
for(auto it : prerequisites){

    int a = it[0];
    int b = it[1];

    adj[b].push_back(a);
    indegree[a]++;
}
```

### Example

```text
prerequisites = [[1,0],[2,0],[3,1],[3,2]]
```

Edges:

```text
0 → 1
0 → 2
1 → 3
2 → 3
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

Course `0` has no prerequisites.

Courses `1` and `2` each have one prerequisite.

Course `3` has two prerequisites.

### Important Rule

```text
[a, b] means b must come before a.

Edge direction: b → a

adj[b].push_back(a)

indegree[a]++
```

---

## 9. Data Structures Used

### Adjacency List

```cpp
vector<vector<int>> adj(n);
```

Stores the courses that depend directly on each course.

### Indegree Array

```cpp
vector<int> indegree(n, 0);
```

Stores the number of remaining incoming prerequisite edges for every course.

### Queue

```cpp
queue<int> q;
```

Stores courses that are currently eligible for completion.

### Answer Vector

```cpp
vector<int> ans;
```

Stores the order in which courses are completed.

The answer vector also helps detect whether all courses have been processed.

---

## 10. Step-by-Step Algorithm

### Step 1: Initialize the graph

Create an adjacency list containing `numCourses` vertices and an indegree array initialized to zero.

### Step 2: Construct directed edges

For every prerequisite `[a,b]`:

- Add the directed edge `b → a`.
- Increment the indegree of course `a`.

### Step 3: Identify starting courses

Traverse all courses.

Insert every course with zero indegree into the queue.

### Step 4: Process eligible courses

While the queue is not empty:

- Extract the front course.
- Remove it from the queue.
- Process its outgoing edges.
- Decrement the indegree of each dependent course.
- Insert a dependent course into the queue when its indegree becomes zero.
- Append the current course to the answer.

### Step 5: Validate the answer

If the number of processed courses is not equal to the total number of courses, a directed cycle exists.

Return an empty vector.

```cpp
if(ans.size() != n){
    return {};
}
```

### Step 6: Return the valid ordering

If all courses have been processed, return the answer vector.

---

## 11. Pseudocode

```text
function findOrder(numCourses, prerequisites):

    n = numCourses

    create adjacency list of size n

    create indegree[n] initialized to zero

    for each prerequisite [a, b]:

        adj[b].push_back(a)

        indegree[a]++

    create empty queue

    create empty answer

    for course from 0 to n-1:

        if indegree[course] == 0:

            queue.push(course)

    while queue is not empty:

        node = queue.front()

        queue.pop()

        for each neighbour in adj[node]:

            indegree[neighbour]--

            if indegree[neighbour] == 0:

                queue.push(neighbour)

        answer.push_back(node)

    if answer.size() != n:

        return empty vector

    return answer
```

---

## 12. C++ Implementation

```cpp
class Solution {
public:

    vector<int> findOrder(
        int numCourses,
        vector<vector<int>>& prerequisites
    ) {

        int n = numCourses;

        vector<vector<int>> adj(n);
        vector<int> indegree(n, 0);

        // Construct the directed dependency graph.
        for(auto it : prerequisites){

            int a = it[0];
            int b = it[1];

            adj[b].push_back(a);
            indegree[a]++;
        }

        queue<int> q;
        vector<int> ans;

        // Insert courses with no prerequisites.
        for(int i = 0; i < n; i++){

            if(indegree[i] == 0){
                q.push(i);
            }
        }

        // Process courses using Kahn's Algorithm.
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

            ans.push_back(node);
        }

        // Detect circular dependencies.
        if(ans.size() != n){
            return {};
        }

        return ans;
    }
};
```

---

## 13. Detailed Dry Run — Valid Ordering

### Input

```text
numCourses = 4

prerequisites = [[1,0],[2,0],[3,1],[3,2]]
```

### Initial State

```text
Adjacency List:

0 : [1,2]
1 : [3]
2 : [3]
3 : []

Indegree: [0,1,1,2]

Queue: [0]

Answer: []
```

### Iteration 1: Process Course 0

Outgoing neighbours:

```text
1, 2
```

Update indegrees:

```text
indegree[1]: 1 → 0

indegree[2]: 1 → 0
```

Both courses become eligible.

```text
Indegree: [0,0,0,2]

Queue: [1,2]

Answer: [0]
```

### Iteration 2: Process Course 1

Outgoing neighbour:

```text
3
```

Update:

```text
indegree[3]: 2 → 1
```

Course `3` still has one remaining prerequisite.

```text
Indegree: [0,0,0,1]

Queue: [2]

Answer: [0,1]
```

### Iteration 3: Process Course 2

Update:

```text
indegree[3]: 1 → 0
```

Course `3` becomes eligible.

```text
Indegree: [0,0,0,0]

Queue: [3]

Answer: [0,1,2]
```

### Iteration 4: Process Course 3

Course `3` has no outgoing neighbours.

```text
Queue: []

Answer: [0,1,2,3]
```

### Final Validation

```cpp
ans.size() == n
```

```text
4 == 4 → true
```

All courses have been completed.

Final answer:

```text
[0,1,2,3]
```

### Dry Run Summary

| Processed Course | Indegree | Queue | Answer |
|---|---|---|---|
| Initial | [0,1,1,2] | [0] | [] |
| 0 | [0,0,0,2] | [1,2] | [0] |
| 1 | [0,0,0,1] | [2] | [0,1] |
| 2 | [0,0,0,0] | [3] | [0,1,2] |
| 3 | [0,0,0,0] | [] | [0,1,2,3] |

---

## 14. Detailed Dry Run — Circular Dependencies

### Input

```text
numCourses = 4

prerequisites = [[1,0],[2,1],[1,2]]
```

Dependency graph:

```text
0 → 1 ⇄ 2

3 (Independent course)
```

Adjacency list:

```text
0 : [1]
1 : [2]
2 : [1]
3 : []
```

Initial state:

```text
Indegree: [0,2,1,0]

Queue: [0,3]

Answer: []
```

### Process Course 0

```text
indegree[1]: 2 → 1

Queue: [3]

Answer: [0]
```

### Process Course 3

Course `3` has no outgoing neighbours.

```text
Queue: []

Answer: [0,3]
```

The queue is empty, but courses `1` and `2` remain unprocessed.

They depend on each other and form a directed cycle.

### Final Validation

```text
ans.size() = 2

numCourses = 4
```

```cpp
if(ans.size() != n){
    return {};
}
```

Final answer:

```text
[]
```

Returning `[0,3]` would be incorrect because the problem requires completing every course, not just the courses that are currently possible to complete.

---

## 15. Correctness Explanation

### Invariant

At every stage of the algorithm, after processing the current vertex and its outgoing edges, the indegree of each unprocessed course represents its remaining incoming dependencies from unprocessed courses.

### Claim 1: Every processed course has satisfied its prerequisites

A course enters the queue only when its indegree becomes zero.

Therefore, all its prerequisite courses have already been processed, or it never had any prerequisites.

Hence, processing the course is valid.

### Claim 2: Every prerequisite relationship is respected

Consider an arbitrary prerequisite `[a,b]`.

The graph contains the directed edge:

```text
b → a
```

Course `a` cannot reach zero indegree until the contribution of this edge has been removed.

That contribution is removed only when course `b` is processed.

Therefore, course `b` appears before course `a` in the final ordering.

### Claim 3: Every course is processed if the graph is a DAG

Every non-empty DAG contains at least one vertex with zero indegree.

After processing a zero-indegree vertex and removing its outgoing edges, the remaining graph is still a DAG.

Consequently, this process continues until all vertices are processed.

### Claim 4: An incomplete ordering indicates a directed cycle

If the queue becomes empty before every course has been processed, every remaining vertex has at least one incoming edge from another remaining vertex.

A finite directed graph in which every vertex has at least one incoming edge must contain a directed cycle.

Therefore, completing all courses is impossible.

### Conclusion

The algorithm returns a valid ordering containing every course if one exists.

Otherwise, it correctly returns an empty vector.

---

## 16. Complexity Analysis

Let:

```text
V = numCourses

E = prerequisites.size()
```

### Time Complexity: O(V + E)

Initializing adjacency list and indegree array:

```text
O(V)
```

Constructing the graph:

```text
O(E)
```

Finding initial zero-indegree courses:

```text
O(V)
```

Processing every course through the queue:

```text
O(V)
```

Processing every outgoing edge:

```text
O(E)
```

Total:

```text
O(V) + O(E) + O(V) + O(V) + O(E)

= O(V + E)
```

### Auxiliary Space Complexity: O(V + E)

Adjacency list constructed by the algorithm:

```text
O(V + E)
```

Indegree array:

```text
O(V)
```

Queue:

```text
O(V)
```

Answer vector:

```text
O(V)
```

Total:

```text
O(V + E)
```

### Important Difference from Standard Topological Sort

In the standard Topological Sort problem, the adjacency list is already provided as input.

Therefore, its additional auxiliary space is O(V).

In Course Schedule II, we construct the adjacency list ourselves from the prerequisite array.

Therefore, the overall additional space is O(V + E).

---

## 17. Why Is a Visited Array Not Required?

Kahn's Algorithm inserts a vertex into the queue only when its indegree becomes zero.

For example:

```text
Initial indegree = 3

3 → 2 → 1 → 0
```

The course becomes eligible exactly when its indegree reaches zero.

Since every incoming edge is processed exactly once, the zero transition occurs only once.

Therefore, a separate visited array is unnecessary.

---

## 18. Personal Mistakes and Learnings

### Mistake 1: Missing the empty vector return condition

During implementation, I initially overlooked the requirement to return an empty vector when completing all courses is impossible.

I implemented the Topological Sort logic but missed the final validation of the generated ordering.

### Incorrect Implementation

```cpp
while(!q.empty()){

    int node = q.front();
    q.pop();

    for(auto it : adj[node]){

        indegree[it]--;

        if(indegree[it] == 0){
            q.push(it);
        }
    }

    ans.push_back(node);
}

return ans;
```

### Why Is This Incorrect?

Kahn's Algorithm may process some vertices even when the graph contains a directed cycle.

Therefore, the generated answer can contain fewer vertices than the total number of courses.

Consider:

```text
numCourses = 3

prerequisites = [[1,2],[2,1]]
```

Dependency graph:

```text
0 (Independent)

1 ⇄ 2
```

Course `0` can be completed.

However, courses `1` and `2` depend on each other.

The algorithm produces:

```text
ans = [0]
```

Returning this answer would be incorrect because not every course can be completed.

The expected answer is:

```text
[]
```

### Correct Implementation

```cpp
if(ans.size() != n){
    return {};
}

return ans;
```

### Understanding return {}

The function has the return type:

```cpp
vector<int>
```

Therefore:

```cpp
return {};
```

returns an empty vector of integers.

It is equivalent to:

```cpp
return vector<int>();
```

or:

```cpp
return vector<int>{};
```

All three are valid.

### Root Cause

I focused on implementing the algorithm but overlooked the problem-specific output requirement for an impossible case.

Knowing the algorithm is not sufficient. The returned answer must also satisfy the complete problem specification.

### How to Prevent This Mistake

Before submitting a solution, always check:

- What should be returned when a valid solution exists?
- What should be returned when no solution exists?
- Can the algorithm produce a partial answer?
- Does the partial answer satisfy the problem?
- Is final validation required?
- Does the problem require an empty vector, false, -1 or another special value?

### Learning

```text
Algorithm completion does not always mean problem completion.
```

Always validate the generated result against the original problem requirements.

For Kahn's Algorithm:

```cpp
ans.size() == n
```

means a complete topological ordering exists.

```cpp
ans.size() != n
```

means the graph contains a directed cycle.

---

## 19. Additional Implementation Learnings

These are revision reminders, not additional mistakes reported during this attempt.

### Learning 1: Always verify edge direction

```cpp
adj[b].push_back(a);
indegree[a]++;
```

A prerequisite `[a,b]` means `b → a`, not `a → b`.

### Learning 2: Use references when iterating over vectors

Current implementation:

```cpp
for(auto it : prerequisites)
```

This copies each prerequisite vector.

A cleaner alternative is:

```cpp
for(const auto& it : prerequisites)
```

This avoids unnecessary copies.

Both implementations are correct.

### Learning 3: Answer insertion position

The current implementation inserts the processed node after decrementing its neighbours' indegrees.

```cpp
for(auto it : adj[node]){
    indegree[it]--;

    if(indegree[it] == 0){
        q.push(it);
    }
}

ans.push_back(node);
```

This is valid because newly eligible neighbours are only added to the queue and cannot be processed until the next iteration.

It is also valid to insert the current node immediately after popping it.

```cpp
int node = q.front();
q.pop();

ans.push_back(node);
```

Both produce the same ordering for the same queue processing sequence.

### Learning 4: Queue termination

```cpp
while(!q.empty())
```

continues processing until no eligible courses remain.

An empty queue does not necessarily mean that all courses have been completed.

The final processed-count check is essential.

---

## 20. Edge Cases

| Input | Expected Behaviour |
|---|---|
| Single course, no prerequisites | Return [0] |
| Multiple courses, no prerequisites | Return all courses |
| Linear dependency chain | Return dependency order |
| Multiple independent courses | Process all eligible courses |
| Multiple valid orderings | Return any valid ordering |
| Disconnected DAG | Include every course |
| Complete directed cycle | Return [] |
| Partial cycle with independent courses | Return [] |
| Self-dependency, if permitted | Return [] |
| Multiple prerequisites for one course | Wait until all are satisfied |

---

## 21. Course Schedule I vs Course Schedule II

| Feature | Course Schedule I | Course Schedule II |
|---|---|---|
| LeetCode ID | 207 | 210 |
| Objective | Check whether all courses can be completed | Return a valid course ordering |
| Return type | bool | vector<int> |
| Main algorithm | Kahn's Algorithm | Kahn's Algorithm |
| Cycle detection | Processed count | Answer size |
| Valid graph | Return true | Return ordering |
| Invalid graph | Return false | Return empty vector |

### Course Schedule I Final Condition

```cpp
return count == numCourses;
```

### Course Schedule II Final Condition

```cpp
if(ans.size() != numCourses){
    return {};
}

return ans;
```

Both problems use the same underlying graph algorithm.

The primary difference is the required output.

---

## 22. Alternative Approach — DFS with Three-State Cycle Detection

Topological Sort can also be performed using DFS.

However, an ordinary boolean visited array is insufficient for detecting directed cycles.

Use three states:

```text
0 → Unvisited

1 → Currently active in recursion

2 → Completely processed
```

If DFS encounters a vertex whose state is `1`, a directed cycle exists.

After exploring every outgoing neighbour, append the current vertex to the answer.

Reverse the answer after completing DFS.

### C++ Implementation

```cpp
class Solution {
public:

    bool dfs(
        int u,
        vector<int>& state,
        vector<int>& ans,
        const vector<vector<int>>& adj
    ){

        state[u] = 1;

        for(int v : adj[u]){

            if(state[v] == 1){
                return false;
            }

            if(state[v] == 0){

                if(!dfs(v, state, ans, adj)){
                    return false;
                }
            }
        }

        state[u] = 2;

        ans.push_back(u);

        return true;
    }

    vector<int> findOrder(
        int numCourses,
        vector<vector<int>>& prerequisites
    ){

        vector<vector<int>> adj(numCourses);

        for(const auto& it : prerequisites){

            adj[it[1]].push_back(it[0]);
        }

        vector<int> state(numCourses, 0);
        vector<int> ans;

        for(int i = 0; i < numCourses; i++){

            if(state[i] == 0){

                if(!dfs(i, state, ans, adj)){
                    return {};
                }
            }
        }

        reverse(ans.begin(), ans.end());

        return ans;
    }
};
```

### Complexity

- Time Complexity: O(V + E)
- Auxiliary Space Complexity: O(V + E), including graph construction.

### Comparison

| Feature | Kahn's Algorithm | DFS |
|---|---|---|
| Data structure | Queue | Recursion stack |
| Cycle detection | Processed count | Three-state tracking |
| Reverse answer | Not required | Required |
| Recursion depth risk | No | Yes |
| Time complexity | O(V + E) | O(V + E) |

---

## 23. Reusable Dependency Ordering Template

```cpp
vector<int> dependencyOrder(
    int n,
    const vector<vector<int>>& dependencies
){

    vector<vector<int>> adj(n);
    vector<int> indegree(n, 0);

    for(const auto& edge : dependencies){

        int dependent = edge[0];
        int prerequisite = edge[1];

        adj[prerequisite].push_back(dependent);

        indegree[dependent]++;
    }

    queue<int> q;
    vector<int> order;

    for(int i = 0; i < n; i++){

        if(indegree[i] == 0){
            q.push(i);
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

    if(order.size() != n){
        return {};
    }

    return order;
}
```

Before reusing this template, verify how the input represents dependency direction and what the problem requires when no valid ordering exists.

---

## 24. Real-World Applications

- University course scheduling.
- Software package dependency resolution.
- Build systems and compilation ordering.
- Project task scheduling.
- CI/CD pipelines.
- Data engineering workflows.
- Machine learning pipeline orchestration.
- Detecting circular dependencies between software modules.

For example, an AI engineering pipeline may contain the following dependencies:

```text
Data Collection
      ↓
Data Preprocessing
      ↓
Feature Engineering
      ↓
Model Training
      ↓
Model Evaluation
      ↓
Model Deployment
```

Topological Sort can determine a valid execution order for such dependency-driven workflows.

---

## 25. Related Problems

| Problem | Pattern |
|---|---|
| GFG Topological Sort | DFS Postorder |
| GFG Kahn's Algorithm | BFS, Indegree |
| LC 207 — Course Schedule | Directed Cycle Detection |
| LC 802 — Find Eventual Safe States | Reverse Graph, Kahn's Algorithm |
| LC 2115 — Find All Possible Recipes | Dependency Resolution |
| LC 2050 — Parallel Courses III | Topological Sort, DP |
| LC 1857 — Largest Color Value in a Directed Graph | Topological Sort, DP |
| GFG Alien Dictionary | Graph Construction, Topological Sort |
| GFG Shortest Path in DAG | Topological Sort, Edge Relaxation |

---

## 26. Interview Questions

### Why is Course Schedule II a graph problem?

Because courses represent vertices and prerequisite relationships represent directed edges.

### Why do we use Topological Sort?

Because every prerequisite must appear before its dependent course in the final ordering.

### Why is the edge b → a for prerequisite [a,b]?

Because course `b` must be completed before course `a`.

### Why do we check the answer size?

Because Kahn's Algorithm may generate a partial ordering when the graph contains a directed cycle.

### Why is a visited array unnecessary?

Each vertex is inserted into the queue when its indegree becomes zero, which occurs at most once.

### Can multiple valid answers exist?

Yes. Different choices among eligible courses may produce different valid topological orderings.

### Why does a directed cycle make course completion impossible?

Every course in the cycle depends on another course in the same cycle, so their prerequisite requirements cannot all be satisfied.

---

## 27. Revision Checklist

- [ ] Identify courses as graph vertices.
- [ ] Convert prerequisite pairs into directed edges.
- [ ] Remember that [a,b] means b → a.
- [ ] Construct an adjacency list independently.
- [ ] Calculate indegrees correctly.
- [ ] Insert all zero-indegree vertices.
- [ ] Implement Kahn's Algorithm without notes.
- [ ] Explain why visited is unnecessary.
- [ ] Explain why a partial ordering can exist.
- [ ] Remember to validate ans.size().
- [ ] Return an empty vector when a cycle exists.
- [ ] Understand the syntax return {}.
- [ ] Explain the difference between Course Schedule I and II.
- [ ] Explain time and auxiliary space complexity.
- [ ] Implement DFS with three-state cycle detection.
- [ ] Solve Find Eventual Safe States independently.

---

## 28. Quick Revision Summary

**Pattern:** Topological Sort, Kahn's Algorithm, Directed Cycle Detection.

**Graph Construction:** Prerequisite [a,b] becomes edge b → a.

**Core Idea:** Complete courses with zero remaining prerequisites.

**Data Structures:** Adjacency list, indegree array, queue and answer vector.

**Cycle Detection:** Compare the processed vertex count with the total number of courses.

**Time Complexity:** O(V + E).

**Auxiliary Space Complexity:** O(V + E).

**Personal Mistake:** Initially overlooked the requirement to return an empty vector when all courses cannot be completed.

### Final Validation

```cpp
if(ans.size() != n){
    return {};
}

return ans;
```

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
Remove Dependencies
       ↓
Validate Processed Count
       ↓
Return Ordering or Empty Vector
```

**Main Takeaway:** A correct algorithm must satisfy both the computational requirements and the problem-specific output conditions.



# Approach 2 — DFS + Stack + Three-Color Method

## 1. Approach Overview

- **Problem:** LC 210 — Course Schedule II
- **Algorithm:** DFS-based Topological Sort
- **Cycle Detection:** Three-Color Method
- **Data Structures:** Adjacency List, State Array, Recursion Stack, Explicit Stack
- **Time Complexity:** O(V + E)
- **Auxiliary Space Complexity:** O(V + E)

## 2. Core Intuition

A valid course ordering can be generated using the reverse finishing order of Depth First Search.

For every directed edge `u → v`, vertex `u` must appear before vertex `v` in the final topological ordering.

DFS first explores the outgoing neighbours of a vertex and pushes the vertex into a stack only after completing its exploration.

Popping elements from this stack produces the reverse finishing order.

However, Course Schedule II does not guarantee that the graph is acyclic. Therefore, directed cycle detection must be integrated into DFS.

## 3. Why Ordinary Visited Array Is Insufficient

A boolean visited array only tells whether a vertex has been visited.

It cannot distinguish between:

- A vertex currently present in the DFS recursion path.
- A vertex whose DFS exploration has already finished.

Encountering a previously visited vertex does not necessarily indicate a directed cycle.

A cycle exists when DFS encounters a vertex that is still active in the current recursion path.

## 4. Three-Color Method

Maintain an integer state array instead of a boolean visited array.

| State | Color | Meaning |
|---|---|---|
| 0 | White | Unvisited |
| 1 | Gray | Currently active in DFS recursion |
| 2 | Black | Completely processed |

The state transition is:

```text
0 → 1 → 2
```

When entering a vertex:

```cpp
vis[u] = 1;
```

While exploring its neighbours:

```cpp
if(vis[v] == 1){
    return true;
}
```

This indicates a back edge and therefore a directed cycle.

If a neighbour is unvisited, recursively explore it.

```cpp
if(vis[v] == 0){
    if(dfs(v, vis, s, adj)){
        return true;
    }
}
```

After processing every outgoing neighbour:

```cpp
vis[u] = 2;
s.push(u);
```

The vertex is now completely processed.

## 5. Understanding the DFS Return Value

In this implementation:

```text
true  → A directed cycle was detected.
false → No directed cycle was detected.
```

The recursive return value must be propagated to every parent call.

```cpp
if(dfs(v, vis, s, adj)){
    return true;
}
```

Ignoring the recursive return value could cause a cycle detected deeper in the recursion to be missed.

## 6. Algorithm

1. Construct the directed adjacency list.
2. Convert every prerequisite `[a,b]` into edge `b → a`.
3. Initialize every vertex state to zero.
4. Create an empty stack.
5. Start DFS from every unvisited vertex.
6. Mark the current vertex as active.
7. Explore every outgoing neighbour:
   - If its state is 1, report a cycle.
   - If its state is 0, recursively explore it.
   - If its state is 2, skip it.
8. Mark the current vertex as completely processed.
9. Push it into the stack.
10. If any DFS call detects a cycle, return an empty vector.
11. Otherwise, pop all stack elements into the answer vector.
12. Return the topological ordering.

## 7. Pseudocode

```text
function dfs(u):

    state[u] = 1

    for each neighbour v of u:

        if state[v] == 1:
            return true

        if state[v] == 0:

            if dfs(v) == true:
                return true

    state[u] = 2

    stack.push(u)

    return false


function findOrder(n, prerequisites):

    construct adjacency list

    initialize state[n] = 0

    create empty stack

    for each vertex u:

        if state[u] == 0:

            if dfs(u) == true:
                return empty vector

    create empty answer

    while stack is not empty:

        answer.push_back(stack.top())

        stack.pop()

    return answer
```

## 8. C++ Implementation

```cpp
class Solution {
public:
    bool dfs(
        int u,
        vector<int>& vis,
        stack<int>& s,
        vector<vector<int>>& adj
    ){

        vis[u] = 1;

        for(auto it : adj[u]){

            // Back edge: directed cycle detected.
            if(vis[it] == 1){
                return true;
            }

            // Explore an unvisited neighbour.
            if(vis[it] == 0){

                if(dfs(it, vis, s, adj)){
                    return true;
                }
            }
        }

        // Mark the vertex as completely processed.
        vis[u] = 2;

        // Store vertices in finishing order.
        s.push(u);

        return false;
    }

    vector<int> findOrder(
        int numCourses,
        vector<vector<int>>& prerequisites
    ){

        int n = numCourses;

        vector<vector<int>> adj(n);

        for(auto it : prerequisites){

            int a = it[0];
            int b = it[1];

            adj[b].push_back(a);
        }

        vector<int> vis(n, 0);
        stack<int> s;

        // Explore every connected component.
        for(int i = 0; i < n; i++){

            if(vis[i] == 0){

                if(dfs(i, vis, s, adj)){
                    return {};
                }
            }
        }

        vector<int> ans;

        // Reverse the DFS finishing order.
        while(!s.empty()){

            ans.push_back(s.top());

            s.pop();
        }

        return ans;
    }
};
```

## 9. Dry Run — Valid DAG

Input:

```text
numCourses = 4

prerequisites = [[1,0],[2,0],[3,1],[3,2]]
```

Graph:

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

Initial state:

```text
vis = [0,0,0,0]
stack = []
```

DFS starts from vertex 0.

| Operation | State Array | Stack (Bottom to Top) |
|---|---|---|
| Enter 0 | [1,0,0,0] | [] |
| Enter 1 | [1,1,0,0] | [] |
| Enter 3 | [1,1,0,1] | [] |
| Finish 3 | [1,1,0,2] | [3] |
| Finish 1 | [1,2,0,2] | [3,1] |
| Enter 2 | [1,2,1,2] | [3,1] |
| Encounter 3 | [1,2,1,2] | [3,1] |
| Finish 2 | [1,2,2,2] | [3,1,2] |
| Finish 0 | [2,2,2,2] | [3,1,2,0] |

When vertex 2 encounters vertex 3, its state is 2.

This does not indicate a cycle because vertex 3 has already been completely processed.

Pop the stack:

```text
0 → 2 → 1 → 3
```

Final answer:

```text
[0,2,1,3]
```

## 10. Dry Run — Directed Cycle

Input:

```text
numCourses = 3

prerequisites = [[1,0],[2,1],[0,2]]
```

Graph:

```text
0 → 1 → 2 → 0
```

| Operation | State Array |
|---|---|
| Initial | [0,0,0] |
| Enter 0 | [1,0,0] |
| Enter 1 | [1,1,0] |
| Enter 2 | [1,1,1] |
| Encounter 0 | Cycle detected |

While processing vertex 2:

```cpp
if(vis[0] == 1){
    return true;
}
```

The result propagates through the recursive calls:

```text
dfs(2) returns true
dfs(1) returns true
dfs(0) returns true
```

The main function returns:

```cpp
return {};
```

No valid course ordering exists.

## 11. Why Push into the Stack After DFS?

Consider:

```text
0 → 1 → 2
```

DFS explores:

```text
0 → 1 → 2
```

Finishing order:

```text
2 → 1 → 0
```

Stack from bottom to top:

```text
[2,1,0]
```

Popping produces:

```text
[0,1,2]
```

This satisfies every dependency.

Pushing a vertex before exploring its neighbours would not generally produce a correct topological ordering when the stack is popped.

## 12. Correctness Explanation

### Cycle Detection

A vertex with state 1 belongs to the current DFS recursion path.

If an outgoing edge leads to such a vertex, the current path together with that edge forms a directed cycle.

Conversely, DFS of a directed graph containing a cycle will encounter a back edge to an active vertex.

Therefore, the three-color method correctly detects directed cycles.

### Topological Ordering

For any edge `u → v` in a DAG:

- If `v` is unvisited, DFS completely processes `v` before finishing `u`.
- If `v` is already completely processed, it has already been pushed into the stack.
- If `v` is active, a cycle exists and the algorithm terminates.

In an acyclic graph, `v` is always pushed before `u`.

Because the stack follows LIFO order, `u` appears before `v` in the final answer.

Therefore, every directed dependency is satisfied.

## 13. Complexity Analysis

Let:

- V = Number of courses.
- E = Number of prerequisite edges.

### Time Complexity: O(V + E)

| Operation | Complexity |
|---|---|
| Construct adjacency list | O(V + E) |
| Initialize state array | O(V) |
| DFS traversal | O(V + E) |
| Stack insertion and removal | O(V) |

Each vertex is explored at most once, and every outgoing edge is examined at most once.

### Auxiliary Space Complexity: O(V + E)

| Data Structure | Space |
|---|---|
| Constructed adjacency list | O(V + E) |
| State array | O(V) |
| Recursive call stack | O(V) |
| Explicit stack | O(V) |
| Answer vector | O(V) |

Excluding the constructed adjacency list, additional space is O(V).

## 14. Edge Cases

| Case | Expected Behaviour |
|---|---|
| Single course | Return the course |
| No prerequisites | Return any ordering |
| Linear dependency chain | Return dependency order |
| Disconnected DAG | Explore every component |
| Multiple valid orderings | Return any valid ordering |
| Directed cycle | Return empty vector |
| Cycle in a disconnected component | Return empty vector |
| Self-loop, if permitted | Detect cycle immediately |
| Edge to completely processed vertex | Skip without reporting a cycle |

## 15. Personal Mistakes and Learnings

### Previous Mistake: Using Only a Boolean Visited Array

In an earlier DFS-based Course Schedule II attempt, I used a boolean visited array and attempted to detect cycles using:

```cpp
if(ans.size() != n){
    return {};
}
```

This works with Kahn's Algorithm but not with ordinary DFS-based Topological Sort.

Ordinary DFS can visit and push every vertex even when the graph contains a directed cycle.

For example:

```text
0 → 1 → 2 → 0
```

A boolean visited array causes DFS to skip vertex 0 when encountered again.

All three vertices can still be pushed into the stack.

Therefore:

```text
ans.size() == n
```

does not prove that a valid topological ordering exists in ordinary DFS.

### Correction

Use three states instead of two:

```cpp
vector<int> vis(n, 0);
```

Detect edges leading to currently active vertices:

```cpp
if(vis[it] == 1){
    return true;
}
```

Propagate the cycle detection result:

```cpp
if(dfs(it, vis, s, adj)){
    return true;
}
```

### Important Learning

Cycle detection conditions depend on the algorithm being used.

For Kahn's Algorithm:

```cpp
ans.size() != n
```

indicates a directed cycle.

For DFS:

```cpp
vis[v] == 1
```

indicates a directed cycle when examining an outgoing edge to vertex v.

These conditions must not be used interchangeably.

### Current Attempt

No additional implementation mistake was reported for the corrected three-color implementation.

## 16. DFS vs Kahn's Algorithm

| Feature | DFS Approach | Kahn's Algorithm |
|---|---|---|
| Traversal | DFS | BFS-style |
| Main data structure | Stack | Queue |
| State tracking | Three-color array | Indegree array |
| Cycle detection | Back edge | Processed vertex count |
| Ordering | Reverse finishing order | Direct dependency order |
| Recursion | Required in this implementation | Not required |
| Time | O(V + E) | O(V + E) |
| Additional space excluding graph | O(V) | O(V) |
| Recursion depth risk | Yes | No |

Both approaches are optimal for this problem.

## 17. Alternative Implementation — Vector Instead of Explicit Stack

Instead of pushing completed vertices into a stack, append them to a vector:

```cpp
vis[u] = 2;
ans.push_back(u);
```

After completing all DFS calls successfully:

```cpp
reverse(ans.begin(), ans.end());
```

This produces the same reverse finishing order and avoids maintaining a separate explicit stack.

The recursive call stack is still required.

## 18. Reusable Three-Color DFS Template

```cpp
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
```

This template can be used for directed cycle detection.

To generate a topological ordering, additionally store each vertex after its DFS exploration finishes and reverse the finishing order.

## 19. Revision Checklist

- [ ] Explain all three vertex states.
- [ ] Distinguish active and completed vertices.
- [ ] Explain why boolean visited is insufficient.
- [ ] Detect a back edge.
- [ ] Propagate recursive return values.
- [ ] Push vertices after DFS completion.
- [ ] Explore every disconnected component.
- [ ] Return an empty vector when a cycle exists.
- [ ] Explain why DFS answer size cannot detect cycles.
- [ ] Implement DFS Topological Sort independently.
- [ ] Implement Kahn's Algorithm independently.
- [ ] Compare both approaches.

## 20. Quick Revision Summary

```text
Enter vertex       → state = 1

Neighbour state 0  → Recursively explore

Neighbour state 1  → Directed cycle

Neighbour state 2  → Skip

Finish vertex      → state = 2

Push into stack    → Store finishing order

Pop stack          → Topological ordering
```

**Main Takeaway:** Three-color DFS combines directed cycle detection with reverse finishing order to generate a valid topological ordering only when the graph is acyclic.