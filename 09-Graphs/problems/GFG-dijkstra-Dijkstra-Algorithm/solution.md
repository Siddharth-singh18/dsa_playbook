# Dijkstra's Algorithm

## 1. Problem Information

| Property | Details |
|---|---|
| Platform | GeeksforGeeks |
| Problem Key | gfg-dijkstra |
| Difficulty | Medium |
| Topic | Graphs |
| Pattern | Single Source Shortest Path |
| Paradigm | Greedy |
| Approach 1 | Set-based Dijkstra |
| Approach 2 | Min-Heap-based Dijkstra |
| Solving Method | Hint-assisted |
| Confidence | Medium |
| Language | C++ |

**Problem Link:** https://www.geeksforgeeks.org/problems/implementing-dijkstra-set-1-adjacency-matrix/1

---

## 2. Problem Understanding

Given a weighted graph represented using an adjacency list and a source vertex `src`, calculate the shortest distance from the source vertex to every other vertex.

Each adjacency entry contains:

```cpp
adj[u] = {{v, wt}, ...};
```

Where:

- `u` is the current vertex.
- `v` is an adjacent vertex.
- `wt` is the weight of the edge connecting them.

Return an array `dist` such that `dist[i]` represents the minimum distance from the source to vertex `i`.

Dijkstra's Algorithm requires non-negative edge weights.

---

## 3. Prerequisites

- Graph representation
- Weighted graphs
- Adjacency lists
- Breadth First Search
- Greedy algorithms
- Edge relaxation
- Priority queues
- Min heaps
- Ordered sets
- C++ pairs

---

## 4. Key Observations

### Observation 1: Ordinary BFS is insufficient

BFS finds shortest paths in unweighted graphs because every edge contributes the same cost.

In weighted graphs, a path containing fewer edges may have a greater total cost.

Consider:

```text
0 ─────10─────→ 2
 \             ↑
  2            3
   ↓           |
   1 ──────────┘
```

Direct path:

```text
0 → 2

Cost = 10
```

Alternative path:

```text
0 → 1 → 2

Cost = 2 + 3 = 5
```

The path containing more edges is shorter in terms of total weight.

Therefore, we must prioritize distance rather than the number of edges.

### Observation 2: Process the minimum-distance vertex first

Dijkstra's Algorithm always selects the vertex having the smallest currently known distance.

This greedy selection is valid when all edge weights are non-negative.

### Observation 3: A vertex's tentative distance can improve

A vertex may initially be discovered through an expensive path.

Later, another path may provide a smaller distance.

Therefore, discovering a vertex does not immediately finalize its shortest distance.

### Observation 4: Relaxation is the fundamental operation

For an edge from `u` to `v` with weight `wt`, check whether reaching `v` through `u` is cheaper than the currently known distance.

```cpp
if(dist[u] + wt < dist[v]){
    dist[v] = dist[u] + wt;
}
```

This operation is called edge relaxation.

### Observation 5: Old distance entries may become outdated

If a vertex was initially inserted with distance 10 and later improved to distance 5, the entry containing distance 10 is no longer useful.

Such an entry is called a stale entry.

---

## 5. Pattern Recognition

| Problem Clue | Algorithmic Interpretation |
|---|---|
| Weighted graph | Weighted shortest path |
| Single source | Single Source Shortest Path |
| Minimum total cost | Distance optimization |
| Non-negative edge weights | Dijkstra's Algorithm |
| Repeatedly select minimum distance | Min heap or ordered set |
| Improve existing distances | Edge relaxation |
| Multiple entries for the same vertex | Stale-entry handling |

### General Recognition Rule

Whenever a problem asks for the minimum cost of reaching vertices from a single source in a graph with non-negative edge weights, consider Dijkstra's Algorithm.

---

## 6. Understanding Edge Relaxation

Suppose:

```text
dist[u] = 4

Edge u → v has weight 3

dist[v] = 10
```

The new candidate distance is:

```text
4 + 3 = 7
```

Since 7 is smaller than 10, update the distance:

```cpp
dist[v] = 7;
```

If the candidate distance is greater than or equal to the existing distance, no update is necessary.

### Relaxation Formula

```text
dist[v] = min(dist[v], dist[u] + wt)
```

In the implementation:

```cpp
if(d + wt < dist[v]){
    dist[v] = d + wt;
}
```

Where `d` is the distance associated with the current extracted vertex.

---

## 7. Basic Approach — Array-Based Dijkstra

Instead of using a set or priority queue, maintain a distance array and repeatedly scan every vertex to find the unprocessed vertex having the smallest distance.

After selecting that vertex, relax all its outgoing edges.

### Pseudocode

```text
initialize all distances to infinity

dist[src] = 0

initialize processed array to false

repeat at most V times:

    find unprocessed vertex u
    having minimum distance

    if no reachable vertex remains:
        break

    mark u as processed

    for each edge u → v with weight wt:

        if dist[u] + wt < dist[v]:

            dist[v] = dist[u] + wt

return dist
```

### Complexity

- Time Complexity: O(V² + E)
- Auxiliary Space Complexity: O(V)

The repeated linear search for the minimum-distance vertex is expensive for large sparse graphs.

This operation can be optimized using a set or min heap.

---

# Approach 1 — Dijkstra Using Set

## 8. Core Intuition

An ordered set maintains its elements in sorted order.

Store each candidate vertex as:

```cpp
{distance, vertex}
```

Because C++ pairs are compared lexicographically, the set automatically places the smallest-distance entry first.

```cpp
set<pair<int,int>> st;
```

Example:

```text
Set:

{2,1}
{5,3}
{8,2}
```

The first element represents vertex 1 with distance 2.

When a better distance is discovered, remove the old entry and insert the updated entry.

This allows the set to maintain at most one active distance entry per vertex.

---

## 9. Data Structures

### Distance Array

```cpp
vector<int> dist(n, INT_MAX);
```

Initially, every vertex is considered unreachable.

The source distance is initialized to zero.

```cpp
dist[src] = 0;
```

### Ordered Set

```cpp
set<pair<int,int>> st;
```

Stores pairs in the format:

```text
{distance, vertex}
```

Distance must be the first element because it determines the primary sorting order.

### Initial Insertion

```cpp
st.insert({0, src});
```

The source is the first vertex available for processing.

---

## 10. Step-by-Step Algorithm

1. Initialize all distances to infinity.
2. Set the source distance to zero.
3. Insert `{0, src}` into the set.
4. While the set is not empty:
   - Extract the smallest-distance pair.
   - Remove that pair from the set.
   - Skip the entry if it is stale.
   - Traverse the outgoing edges of the extracted vertex.
   - Calculate the candidate distance for each neighbour.
   - If the candidate distance is smaller:
     - Remove the neighbour's previous distance entry, if present.
     - Update the distance array.
     - Insert the updated distance entry.
5. Return the distance array.

---

## 11. Pseudocode

```text
function dijkstra(adj, src):

    n = number of vertices

    dist[n] = infinity

    create ordered set st

    dist[src] = 0

    st.insert({0, src})

    while st is not empty:

        (d, u) = smallest element of st

        remove smallest element

        if d > dist[u]:

            continue

        for each neighbour (v, wt) of u:

            if d + wt < dist[v]:

                if dist[v] is not infinity:

                    remove {dist[v], v} from st

                dist[v] = d + wt

                st.insert({dist[v], v})

    return dist
```

---

## 12. C++ Implementation — Set

**File:** `solution.cpp`

```cpp
class Solution {
public:
    vector<int> dijkstra(
        vector<vector<vector<int>>>& adj,
        int src
    ) {

        int n = adj.size();

        vector<int> dist(n, INT_MAX);

        set<pair<int,int>> st;

        dist[src] = 0;

        st.insert({0, src});

        while(!st.empty()){

            auto& it = *st.begin();

            int d = it.first;
            int node = it.second;

            st.erase(it);

            // Defensive stale-entry check.
            if(d > dist[node]){
                continue;
            }

            for(auto adjNode : adj[node]){

                int v = adjNode[0];
                int wt = adjNode[1];

                // Edge relaxation.
                if(d + wt < dist[v]){

                    // Remove the previous distance entry.
                    if(dist[v] != INT_MAX){
                        st.erase({dist[v], v});
                    }

                    dist[v] = d + wt;

                    // Insert the updated distance.
                    st.insert({dist[v], v});
                }
            }
        }

        return dist;
    }
};
```

---

## 13. Understanding Set Operations

### Extract Minimum

```cpp
auto& it = *st.begin();
```

`st.begin()` returns an iterator pointing to the smallest element.

Dereferencing the iterator gives the stored pair.

### Store Distance and Vertex

```cpp
int d = it.first;
int node = it.second;
```

The values are copied before erasing the set element.

### Remove the Current Entry

```cpp
st.erase(it);
```

After erasing the element, the reference `it` becomes invalid.

The current implementation is safe because it does not access `it` again.

A cleaner alternative is:

```cpp
auto [d, node] = *st.begin();

st.erase(st.begin());
```

This uses C++17 structured bindings and erases directly through the iterator.

### Remove an Outdated Entry

```cpp
if(dist[v] != INT_MAX){
    st.erase({dist[v], v});
}
```

The previous distance must be erased before updating `dist[v]`.

Incorrect ordering:

```cpp
dist[v] = d + wt;

st.erase({dist[v], v});
```

This attempts to erase the new distance instead of the previous one.

Correct ordering:

```cpp
st.erase({dist[v], v});

dist[v] = d + wt;

st.insert({dist[v], v});
```

If the old pair does not exist in the set, `erase()` simply removes nothing.

---

## 14. Detailed Dry Run — Set Approach

Consider the following directed weighted graph:

```text
0 → 1 (4)
0 → 2 (1)
2 → 1 (2)
2 → 3 (5)
1 → 3 (1)
```

Source:

```text
src = 0
```

Initial state:

```text
dist = [0, INF, INF, INF]

set = {(0,0)}
```

### Iteration 1: Extract (0,0)

Relax outgoing edges:

```text
0 → 1:

0 + 4 = 4

dist[1] = 4
```

```text
0 → 2:

0 + 1 = 1

dist[2] = 1
```

Updated state:

```text
dist = [0,4,1,INF]

set = {(1,2),(4,1)}
```

### Iteration 2: Extract (1,2)

Relax edge `2 → 1`:

```text
1 + 2 = 3

3 < 4
```

Remove the old entry:

```text
erase (4,1)
```

Insert the improved entry:

```text
insert (3,1)
```

Relax edge `2 → 3`:

```text
1 + 5 = 6

dist[3] = 6
```

Updated state:

```text
dist = [0,3,1,6]

set = {(3,1),(6,3)}
```

### Iteration 3: Extract (3,1)

Relax edge `1 → 3`:

```text
3 + 1 = 4

4 < 6
```

Remove `(6,3)` and insert `(4,3)`.

Updated state:

```text
dist = [0,3,1,4]

set = {(4,3)}
```

### Iteration 4: Extract (4,3)

Vertex 3 has no outgoing edges.

```text
set = {}
```

Final answer:

```text
[0,3,1,4]
```

### Dry Run Summary

| Extracted Pair | Distance Array | Set |
|---|---|---|
| Initial | [0,INF,INF,INF] | {(0,0)} |
| (0,0) | [0,4,1,INF] | {(1,2),(4,1)} |
| (1,2) | [0,3,1,6] | {(3,1),(6,3)} |
| (3,1) | [0,3,1,4] | {(4,3)} |
| (4,3) | [0,3,1,4] | {} |

---

## 15. Complexity Analysis — Set

Let:

- V = Number of vertices.
- E = Number of edges.

### Time Complexity: O((V + E) log V)

Distance initialization requires O(V).

Every vertex is processed at most once with its finalized shortest distance.

Every outgoing edge is examined at most once.

A successful relaxation may require:

- Removing the old pair: O(log V).
- Inserting the updated pair: O(log V).

The set maintains at most V active entries.

Therefore, the overall time complexity is:

```text
O((V + E) log V)
```

For connected graphs, this is commonly expressed as:

```text
O(E log V)
```

### Auxiliary Space Complexity: O(V)

| Data Structure | Space |
|---|---|
| Distance array | O(V) |
| Ordered set | O(V) |

The input adjacency list is excluded from auxiliary space.

---

# Approach 2 — Dijkstra Using Priority Queue

## 16. Core Intuition

Dijkstra's Algorithm only needs to repeatedly extract the candidate having the smallest distance.

A min heap supports this operation efficiently.

In C++, a priority queue is a max heap by default.

To create a min heap:

```cpp
priority_queue<
    pair<int,int>,
    vector<pair<int,int>>,
    greater<pair<int,int>>
> pq;
```

Each pair represents:

```text
{distance, vertex}
```

Unlike a set, `std::priority_queue` does not directly support removing an arbitrary old distance entry.

Therefore, whenever a better distance is discovered, insert a new pair without removing the old pair.

The old entry will be ignored when it is eventually extracted.

This technique is called lazy deletion.

---

## 17. Understanding Lazy Deletion

Suppose vertex 1 is initially discovered with distance 10.

```text
dist[1] = 10

pq = {(10,1)}
```

Later, a better path with distance 5 is discovered.

```text
dist[1] = 5

pq = {(5,1),(10,1)}
```

The min heap extracts `(5,1)` first.

Eventually, it extracts `(10,1)`.

However:

```text
10 > dist[1]

10 > 5
```

The old entry is stale and must be skipped.

```cpp
if(d > dist[node]){
    continue;
}
```

This prevents repeated exploration of the vertex's adjacency list.

---

## 18. Step-by-Step Algorithm

1. Initialize all distances to infinity.
2. Set the source distance to zero.
3. Create a min heap storing distance-vertex pairs.
4. Insert `{0, src}`.
5. While the priority queue is not empty:
   - Extract the minimum-distance pair.
   - Remove the pair from the heap.
   - Skip it if its distance is greater than the current recorded distance.
   - Traverse every outgoing edge.
   - Relax the edge if a shorter path is discovered.
   - Update the distance and insert a new pair.
6. Return the distance array.

---

## 19. Pseudocode

```text
function dijkstra(adj, src):

    n = number of vertices

    dist[n] = infinity

    create min heap pq

    dist[src] = 0

    pq.push({0, src})

    while pq is not empty:

        (d, u) = pq.top()

        pq.pop()

        if d > dist[u]:

            continue

        for each neighbour (v, wt) of u:

            if d + wt < dist[v]:

                dist[v] = d + wt

                pq.push({dist[v], v})

    return dist
```

---

## 20. C++ Implementation — Priority Queue

**File:** `solution_pq.cpp`

```cpp
class Solution {
public:
    vector<int> dijkstra(
        vector<vector<vector<int>>>& adj,
        int src
    ) {

        int n = adj.size();

        vector<int> dist(n, INT_MAX);

        priority_queue<
            pair<int,int>,
            vector<pair<int,int>>,
            greater<pair<int,int>>
        > pq;

        dist[src] = 0;

        pq.push({0, src});

        while(!pq.empty()){

            int d = pq.top().first;
            int node = pq.top().second;

            pq.pop();

            // Skip outdated entries before traversing neighbours.
            if(d > dist[node]){
                continue;
            }

            for(auto it : adj[node]){

                int v = it[0];
                int wt = it[1];

                // Edge relaxation.
                if(d + wt < dist[v]){

                    dist[v] = d + wt;

                    pq.push({dist[v], v});
                }
            }
        }

        return dist;
    }
};
```

---

## 21. Understanding the Priority Queue Declaration

```cpp
priority_queue<
    pair<int,int>,
    vector<pair<int,int>>,
    greater<pair<int,int>>
> pq;
```

### First Template Argument

```cpp
pair<int,int>
```

Defines the type of element stored in the heap.

### Second Template Argument

```cpp
vector<pair<int,int>>
```

Defines the underlying container.

### Third Template Argument

```cpp
greater<pair<int,int>>
```

Changes the default max heap into a min heap.

Pairs are compared lexicographically.

The smallest distance is prioritized.

If two distances are equal, the smaller vertex number is prioritized. This tie-breaking rule does not affect shortest-path correctness.

---

## 22. Detailed Dry Run — Priority Queue

Use the same graph:

```text
0 → 1 (4)
0 → 2 (1)
2 → 1 (2)
2 → 3 (5)
1 → 3 (1)
```

Source:

```text
src = 0
```

Initial state:

```text
dist = [0,INF,INF,INF]

pq = {(0,0)}
```

### Iteration 1: Extract (0,0)

Relax edges to vertices 1 and 2.

```text
dist = [0,4,1,INF]

pq = {(1,2),(4,1)}
```

### Iteration 2: Extract (1,2)

Improve the distance of vertex 1 from 4 to 3.

Discover vertex 3 with distance 6.

```text
dist = [0,3,1,6]

pq = {(3,1),(4,1),(6,3)}
```

Notice that the old entry `(4,1)` remains in the heap.

### Iteration 3: Extract (3,1)

Improve the distance of vertex 3 from 6 to 4.

```text
dist = [0,3,1,4]

pq = {(4,1),(4,3),(6,3)}
```

### Iteration 4: Extract (4,1)

Check:

```text
d = 4

dist[1] = 3

4 > 3
```

The entry is stale.

Skip the entire iteration.

```text
pq = {(4,3),(6,3)}
```

### Iteration 5: Extract (4,3)

The distance is current.

Vertex 3 has no outgoing edges.

```text
pq = {(6,3)}
```

### Iteration 6: Extract (6,3)

Check:

```text
6 > dist[3]

6 > 4
```

This entry is stale.

Skip it.

The priority queue is now empty.

Final answer:

```text
[0,3,1,4]
```

### Dry Run Summary

The heap entries below are displayed in extraction-priority order, not their physical internal heap arrangement.

| Extracted Pair | Action | Distance Array |
|---|---|---|
| (0,0) | Relax neighbours | [0,4,1,INF] |
| (1,2) | Improve distances | [0,3,1,6] |
| (3,1) | Improve vertex 3 | [0,3,1,4] |
| (4,1) | Skip stale entry | [0,3,1,4] |
| (4,3) | Process vertex 3 | [0,3,1,4] |
| (6,3) | Skip stale entry | [0,3,1,4] |

---

## 23. Complexity Analysis — Priority Queue

### Time Complexity

Every successful relaxation inserts a new pair into the heap.

There can be O(E) successful relaxations.

Therefore, the priority queue may contain O(E) entries in the worst case.

Each insertion and extraction requires O(log E).

The overall complexity is:

```text
O(V + E log(E + 1))
```

For simple graphs, where E is at most V², this is commonly expressed as:

```text
O((V + E) log V)
```

For connected simple graphs:

```text
O(E log V)
```

The stale-entry check ensures that outdated entries do not cause repeated adjacency-list exploration.

### Auxiliary Space Complexity: O(V + E)

| Data Structure | Space |
|---|---|
| Distance array | O(V) |
| Priority queue | O(E) worst case |

The input adjacency list is excluded.

---

## 24. Correctness Explanation

### Invariant

Every finite value in the distance array represents the cost of an actual path from the source to the corresponding vertex.

Therefore, a tentative distance cannot be smaller than the actual shortest-path distance.

### Greedy Selection

Suppose vertex `u` is extracted with the smallest current tentative distance.

Assume that a shorter path to `u` exists through some unprocessed vertex.

On that shorter path, consider the first unprocessed vertex `x`.

Its predecessor must already have been processed.

When that predecessor was processed, the edge leading to `x` would have been relaxed.

Because all edge weights are non-negative, the tentative distance of `x` would be no greater than the cost of the assumed shorter path to `u`.

This contradicts the selection of `u` as the minimum-distance vertex.

Therefore, the extracted current distance of `u` is its actual shortest-path distance.

### Edge Relaxation

After finalizing `u`, relaxing its outgoing edges discovers potentially shorter paths to its neighbours.

The distance array is updated only when a strictly better path is found.

### Stale Entries

An entry with a distance greater than the current recorded distance represents an outdated path.

Ignoring it cannot eliminate a shorter path because a better entry has already been discovered.

### Conclusion

Every reachable vertex is eventually processed with its correct shortest distance.

Unreachable vertices retain their initial infinity value.

Therefore, both implementations correctly calculate single-source shortest paths for non-negative weighted graphs.

---

## 25. Personal Mistakes and Learnings

### Mistake 1: Incorrect placement of the stale-entry check

During implementation, I placed the following condition inside the neighbour traversal loop:

```cpp
if(d > dist[node]){
    continue;
}
```

I encountered TLE and used a hint to correct the implementation.

### Incorrect Structure

```cpp
while(!pq.empty()){

    int d = pq.top().first;
    int node = pq.top().second;

    pq.pop();

    for(auto it : adj[node]){

        if(d > dist[node]){
            continue;
        }

        int v = it[0];
        int wt = it[1];

        if(d + wt < dist[v]){

            dist[v] = d + wt;

            pq.push({dist[v], v});
        }
    }
}
```

### Why This Is Inefficient

The stale-entry condition depends only on the extracted distance and vertex.

It does not depend on the current neighbour.

If an extracted entry is stale, every outgoing edge will be skipped.

However, placing the condition inside the loop still forces the algorithm to iterate over the entire adjacency list.

It also evaluates the same condition repeatedly.

Suppose a stale vertex has 1,000 outgoing edges.

The incorrect structure performs 1,000 unnecessary loop iterations.

The correct structure performs one condition check and skips the entire iteration.

Repeated stale entries for high-degree vertices can cause significant unnecessary work in the priority queue implementation.

### Correct Structure

```cpp
while(!pq.empty()){

    int d = pq.top().first;
    int node = pq.top().second;

    pq.pop();

    if(d > dist[node]){
        continue;
    }

    for(auto it : adj[node]){

        int v = it[0];
        int wt = it[1];

        if(d + wt < dist[v]){

            dist[v] = d + wt;

            pq.push({dist[v], v});
        }
    }
}
```

### Understanding the Scope of continue

When `continue` is inside the `for` loop, it skips only the current neighbour iteration.

When `continue` is inside the outer `while` loop, before the `for` loop, it skips processing the entire extracted entry.

This distinction is important for nested loops.

### Set-Specific Clarification

In the set implementation, previous distance entries are explicitly erased before inserting improved distances.

Therefore, stale entries normally do not exist.

The stale-entry check is defensive in that implementation.

In the priority queue implementation, stale entries naturally occur because arbitrary old entries are not removed.

Consequently, the check is particularly important for priority queue-based Dijkstra.

The exact cause of the original TLE has not been independently benchmarked.

### Root Cause

I understood the stale-entry condition but placed it at the wrong loop level.

This caused unnecessary work instead of rejecting the entire outdated entry immediately.

### How to Prevent This Mistake

Before placing a condition inside a loop, ask:

- Does this condition depend on the loop variable?
- Does it invalidate the current neighbour or the entire vertex?
- Can the condition be evaluated before entering the loop?
- Which loop will `continue` affect?
- Am I repeating a calculation unnecessarily?

### General Learning

Reject invalid or outdated states as early as possible.

Do not enter an expensive loop if the entire state can already be discarded.

### Attempt Record

- Solving method: Hint-assisted.
- Confidence: Medium.
- Revision focus: Stale entries, nested-loop control flow and edge relaxation.

---

## 26. Additional Implementation Learnings

These are revision reminders, not additional reported mistakes.

### Learning 1: Use Strict Relaxation

```cpp
if(d + wt < dist[v])
```

Avoid unnecessary insertion when the new distance equals the existing distance.

Using a non-strict condition may repeatedly insert equal-distance entries, particularly in graphs containing zero-weight cycles.

### Learning 2: Do Not Mark Visited When Inserting

Unlike ordinary BFS, discovering a vertex does not guarantee that its shortest distance has been found.

A shorter path may be discovered later.

A vertex's shortest distance is finalized when its current minimum-distance entry is extracted.

### Learning 3: Avoid Integer Overflow

The current implementations use:

```cpp
vector<int> dist(n, INT_MAX);
```

This is suitable only when candidate distances fit within the integer range.

For larger constraints, use:

```cpp
using ll = long long;

const ll INF = LLONG_MAX;

vector<ll> dist(n, INF);
```

The heap or set must also store `long long` distances.

```cpp
pair<long long, int>
```

Choose an infinity value and arithmetic strategy consistent with the problem's maximum possible path cost.

### Learning 4: Avoid Unnecessary Copies

Current implementation:

```cpp
for(auto it : adj[node])
```

Alternative:

```cpp
for(const auto& it : adj[node])
```

This avoids copying the adjacency entry.

### Learning 5: Preserve Pair Ordering

Correct:

```cpp
{distance, vertex}
```

Incorrect for the intended comparator:

```cpp
{vertex, distance}
```

The data structure must prioritize distance, not vertex number.

---

## 27. Set vs Priority Queue

| Feature | Set | Priority Queue |
|---|---|---|
| Data structure | Ordered balanced search tree | Binary heap |
| Extract minimum | begin() | top() |
| Insert | insert() | push() |
| Remove minimum | erase() | pop() |
| Remove arbitrary entry | Supported | Not directly supported |
| Old distance entries | Explicitly removed | Retained until extracted |
| Update strategy | Erase and reinsert | Lazy insertion |
| Stale-entry check | Usually redundant | Important |
| Maximum active entries | O(V) | O(E) |
| Auxiliary space | O(V) | O(V + E) |
| Practical performance | Often higher overhead | Often faster |
| Typical interview preference | Valid alternative | Common default |

Both approaches are correct and efficient.

Priority queues often have lower constant-factor overhead because their default underlying container is a vector.

A set can be useful when explicitly removing old entries is desirable.

---

## 28. Why Dijkstra Does Not Work With Negative Weights

Consider:

```text
0 → 1 (2)
0 → 2 (5)
2 → 1 (-10)
```

Initially:

```text
dist[1] = 2

dist[2] = 5
```

Dijkstra's greedy selection would finalize vertex 1 before vertex 2.

However, the actual shortest path to vertex 1 is:

```text
0 → 2 → 1

Cost = 5 - 10 = -5
```

A negative edge invalidates the assumption that an extracted minimum-distance vertex is permanently finalized.

Some implementations that allow repeated processing may still obtain correct results on particular negative-edge graphs, but Dijkstra's standard correctness and complexity guarantees no longer apply.

For graphs containing negative edge weights, consider Bellman-Ford.

For a weighted DAG, topological-order relaxation can handle negative edges as well.

---

## 29. Shortest Path Algorithm Selection

| Graph Type | Suitable Algorithm |
|---|---|
| Unweighted graph | BFS |
| Equal positive edge weights | BFS with distance scaling |
| Edge weights only 0 and 1 | 0-1 BFS |
| Non-negative weighted graph | Dijkstra |
| Weighted DAG | Topological-order relaxation |
| Negative edge weights | Bellman-Ford |
| All-pairs shortest paths | Floyd-Warshall or repeated suitable SSSP algorithms |
| Negative cycle detection | Bellman-Ford |

Always examine edge-weight constraints before choosing a shortest-path algorithm.

---

## 30. Edge Cases

| Case | Expected Behaviour |
|---|---|
| Single vertex | Source distance is zero |
| Disconnected graph | Unreachable vertices retain infinity |
| Zero-weight edges | Supported |
| Multiple paths to a vertex | Keep the minimum distance |
| Equal-cost paths | Either path is acceptable |
| Parallel edges | Relax each edge independently |
| Non-negative self-loop | Does not improve distance |
| Negative edge weights | Standard Dijkstra is not guaranteed |
| Very large weights | Use a sufficiently wide integer type |
| Multiple stale heap entries | Skip before neighbour traversal |

The required representation for unreachable vertices should be checked against the problem specification.

---

## 31. Reusable Dijkstra Template

```cpp
vector<long long> dijkstra(
    int n,
    const vector<vector<pair<int,int>>>& adj,
    int src
){

    using ll = long long;
    using P = pair<ll,int>;

    const ll INF = LLONG_MAX;

    vector<ll> dist(n, INF);

    priority_queue<P, vector<P>, greater<P>> pq;

    dist[src] = 0;

    pq.push({0, src});

    while(!pq.empty()){

        auto [d, u] = pq.top();

        pq.pop();

        if(d > dist[u]){
            continue;
        }

        for(const auto& [v, wt] : adj[u]){

            // Assumes non-negative edge weights.
            if(d > INF - wt){
                continue;
            }

            if(d + wt < dist[v]){

                dist[v] = d + wt;

                pq.push({dist[v], v});
            }
        }
    }

    return dist;
}
```

This template uses C++17 structured bindings and long long distances.

Adapt the adjacency representation and unreachable-distance convention to the actual problem.

---

## 32. Real-World Applications

- Road network routing.
- GPS navigation systems.
- Network packet routing.
- Robot path planning.
- Minimum-cost transportation.
- Game character movement.
- Logistics optimization.
- Graph-based recommendation systems.

Dijkstra's Algorithm is useful whenever a system must find minimum-cost paths through a non-negative weighted network.

---

## 33. Related Problems

| Problem | Pattern |
|---|---|
| LC 743 — Network Delay Time | Standard Dijkstra |
| GFG — Shortest Path in Weighted Undirected Graph | Dijkstra and path reconstruction |
| LC 1631 — Path With Minimum Effort | Modified Dijkstra |
| LC 1514 — Path with Maximum Probability | Modified priority queue |
| LC 778 — Swim in Rising Water | Minimax path |
| LC 1976 — Number of Ways to Arrive at Destination | Dijkstra and path counting |
| LC 1368 — Minimum Cost to Make at Least One Valid Path in a Grid | 0-1 BFS |
| LC 787 — Cheapest Flights Within K Stops | State-constrained shortest path |

---

## 34. Interview Questions

### Why is Dijkstra a greedy algorithm?

It repeatedly selects the vertex with the smallest tentative distance and finalizes that distance under the non-negative edge-weight assumption.

### What is edge relaxation?

Updating a vertex's tentative distance when a shorter path through another vertex is discovered.

### Why use a min heap instead of a normal queue?

Weighted shortest paths must prioritize minimum total distance rather than insertion order.

### What is a stale entry?

A stored distance-vertex pair whose distance is greater than the currently recorded best distance.

### Why place the stale-entry check before the neighbour loop?

Because the entire extracted entry is outdated, so none of its outgoing edges need to be explored.

### Why does the set approach remove old entries?

To maintain at most one active distance entry per vertex.

### Why does the priority queue approach retain old entries?

The standard priority queue does not support direct removal of arbitrary elements.

### Is a visited array necessary?

No. The distance array and stale-entry check are sufficient for these implementations.

### Can Dijkstra handle zero-weight edges?

Yes. Zero is non-negative.

### Can Dijkstra handle negative edges?

The standard algorithm is not guaranteed to work correctly with negative edge weights.

---

## 35. Revision Checklist

- [ ] Explain why ordinary BFS fails for weighted graphs.
- [ ] Understand single-source shortest paths.
- [ ] Explain the greedy selection property.
- [ ] Implement edge relaxation independently.
- [ ] Remember distance-vertex pair ordering.
- [ ] Implement a C++ min heap.
- [ ] Implement set-based Dijkstra.
- [ ] Remove old set entries before updating distances.
- [ ] Explain lazy deletion.
- [ ] Identify stale priority queue entries.
- [ ] Place stale-entry checks before neighbour traversal.
- [ ] Understand continue in nested loops.
- [ ] Explain why visited-on-insertion is incorrect.
- [ ] Explain why negative weights invalidate Dijkstra.
- [ ] Understand integer overflow risks.
- [ ] Compare set and priority queue complexity.
- [ ] Dry run both approaches without notes.
- [ ] Reimplement both approaches independently.
- [ ] Solve Network Delay Time without hints.

---

## 36. Quick Revision Summary

**Pattern:** Single Source Shortest Path.

**Paradigm:** Greedy.

**Condition:** Non-negative edge weights.

**Approaches:** Ordered set and min heap.

**Core Operation:** Edge relaxation.

**Personal Mistake:** Placed the stale-entry condition inside the neighbour loop instead of before it.

**Solving Method:** Hint-assisted.

**Confidence:** Medium.

### Mental Template

```text
Initialize Distances
         ↓
Source Distance = 0
         ↓
Insert Source
         ↓
Extract Minimum Distance
         ↓
Skip Stale Entry
         ↓
Traverse Neighbours
         ↓
Relax Edges
         ↓
Update Distance
         ↓
Insert Improved Entry
         ↓
Repeat Until Empty
```

### Most Important Code Pattern

```cpp
while(!pq.empty()){

    auto [d, u] = pq.top();

    pq.pop();

    if(d > dist[u]){
        continue;
    }

    for(auto edge : adj[u]){

        int v = edge[0];
        int wt = edge[1];

        if(d + wt < dist[v]){

            dist[v] = d + wt;

            pq.push({dist[v], v});
        }
    }
}
```

**Main Takeaway:** Dijkstra's Algorithm efficiently finds shortest paths by repeatedly processing the minimum-distance vertex, relaxing outgoing edges and avoiding unnecessary processing of outdated distance entries.