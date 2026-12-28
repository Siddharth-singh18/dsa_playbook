# 994. Rotting Oranges

## 1. Problem Information

| Property | Details |
|---|---|
| Platform | LeetCode |
| Problem ID | 994 |
| Difficulty | Medium |
| Topic | Graphs |
| Patterns | Multi-Source BFS, Grid Traversal |
| Data Structures | Queue, 2D Visited Matrix |
| Language | C++ |
| Solving Method | Hint-assisted |

**Problem Link:** https://leetcode.com/problems/rotting-oranges/

---

## 2. Problem Understanding

We are given an `n × m` grid where each cell contains one of three values:

- `0` — Empty cell.
- `1` — Fresh orange.
- `2` — Rotten orange.

Every minute, a rotten orange infects all adjacent fresh oranges in four directions: up, down, left and right.

Return the minimum number of minutes required to rot all fresh oranges.

If any fresh orange cannot become rotten, return `-1`.

### Example

Input:

```
2 1 1
1 1 0
0 1 1
```

Output:

```
4
```

### Constraints

- `1 <= n, m <= 10`
- `grid[i][j]` is either `0`, `1` or `2`.

---

## 3. Key Observations

### Observation 1: The grid is an implicit graph

Each cell can be considered a graph node.

Two cells are adjacent if they share a horizontal or vertical boundary.

For a cell `(i, j)`, its four possible neighbours are:

```
             (i-1, j)
                 |
(i, j-1) ---- (i, j) ---- (i, j+1)
                 |
             (i+1, j)
```

There is no need to explicitly construct an adjacency list because neighbours can be calculated directly using coordinates.

### Observation 2: Infection spreads level by level

Every rotten orange infects its adjacent fresh oranges in exactly one minute.

This is equivalent to traversing an unweighted graph where every edge has a cost of one.

BFS is suitable because it explores nodes in increasing order of distance.

### Observation 3: Multiple starting points exist

There can be multiple rotten oranges in the initial grid.

All of them spread infection simultaneously.

Therefore, running BFS from only one rotten orange is insufficient.

We need Multi-Source BFS.

### Observation 4: The first visit gives the minimum infection time

Since all initial rotten oranges enter the queue with time zero, the first time a fresh orange is reached represents its minimum infection time from any initial rotten orange.

### Observation 5: The answer is the maximum infection time

We need to wait until the last reachable fresh orange becomes rotten.

Therefore:

```
answer = maximum infection time of all oranges
```

However, if any fresh orange remains unvisited after BFS, the answer is `-1`.

---

## 4. Pattern Recognition

The following clues indicate Multi-Source BFS:

| Problem clue | Algorithmic interpretation |
|---|---|
| Multiple rotten oranges | Multiple starting sources |
| Simultaneous infection | Multi-source traversal |
| Infection takes one minute | Unit edge weight |
| Four adjacent directions | Implicit grid graph |
| Minimum infection time | Shortest distance using BFS |
| All oranges must become rotten | Reachability check |

### General Recognition Rule

Whenever multiple sources simultaneously spread something through an unweighted graph or grid, consider Multi-Source BFS.

Examples include:

- Infection spreading.
- Fire spreading.
- Distance to the nearest zero.
- Distance to the nearest hospital or facility.
- Simultaneous expansion from multiple starting points.

---

## 5. Brute Force Approach — Simulation

### Intuition

Simulate the infection process minute by minute.

During every minute:

1. Traverse the entire grid.
2. Find all fresh oranges adjacent to currently rotten oranges.
3. Store those oranges temporarily.
4. Convert all collected oranges into rotten oranges simultaneously.
5. Increment the time.

Repeat until no new orange can become rotten.

Finally, check whether any fresh orange remains.

### Why temporary storage is necessary

If we immediately update oranges while traversing the grid, a newly infected orange might infect another orange during the same minute.

This would incorrectly allow infection to spread multiple steps in one minute.

### Pseudocode

```
minutes = 0

while true:

    newlyRotten = empty list

    for every cell (i, j):

        if grid[i][j] == 1:

            if any valid neighbour is rotten:

                add (i, j) to newlyRotten

    if newlyRotten is empty:

        break

    for every cell in newlyRotten:

        mark cell as rotten

    minutes++

if any fresh orange remains:

    return -1

return minutes
```

### Complexity

Let `N = n × m`.

In the worst case, infection may spread to only one new orange per minute.

Each minute requires traversing the entire grid.

- Time Complexity: `O(N²)` or `O((n × m)²)`
- Auxiliary Space Complexity: `O(N)`

### Limitations

- Repeatedly traverses the entire grid.
- Processes cells that have already been handled.
- Performs unnecessary work during every minute.

We can optimize this by processing only the oranges that are currently spreading infection.

---

## 6. Optimal Approach — Multi-Source BFS

### Intuition

Instead of scanning the entire grid every minute, maintain a queue containing oranges that can spread infection.

Initially, insert all rotten oranges into the queue with infection time zero.

Whenever we process an orange, check its four neighbours.

If a neighbour is:

- Inside the grid.
- A fresh orange.
- Not previously visited.

Then it becomes infected at `currentTime + 1`.

Mark it as visited and insert it into the queue.

Continue until the queue becomes empty.

---

## 7. Data Structures Used

### Queue

```cpp
queue<pair<pair<int,int>,int>> q;
```

Each queue element stores:

```
{{row, column}, infectionTime}
```

For example:

```cpp
q.push({{2,1},3});
```

This means that the orange at row `2`, column `1` becomes rotten at minute `3`.

The queue follows FIFO order, ensuring that oranges with earlier infection times are processed first.

### Visited Matrix

```cpp
vector<vector<bool>> vis(n, vector<bool>(m, false));
```

The visited matrix records which originally fresh oranges have already been infected.

- `false`: The fresh orange has not been infected.
- `true`: The fresh orange has been infected and discovered by BFS.

The original grid remains unchanged throughout this implementation.

Initially rotten oranges do not need to be marked visited because BFS only enqueues neighbouring cells whose original grid value is `1`.

### Answer Variable

```cpp
int ans = 0;
```

During BFS:

```cpp
ans = max(ans, time);
```

This stores the maximum infection time encountered.

---

## 8. Step-by-Step Algorithm

### Step 1: Initialization

- Find the number of rows and columns.
- Initialize the answer to zero.
- Create a visited matrix initialized with false.
- Create a queue storing coordinates and infection time.

### Step 2: Insert all initial sources

Traverse the entire grid.

Whenever a cell contains `2`, insert its coordinates into the queue with time zero.

### Step 3: Perform BFS

While the queue is not empty:

1. Extract the front orange's coordinates and infection time.
2. Remove it from the queue.
3. Update the maximum infection time.
4. Check its four adjacent cells.
5. For every valid, unvisited fresh orange:
   - Insert it into the queue with `time + 1`.
   - Mark it as visited immediately.

### Step 4: Check unreachable oranges

Traverse the original grid again.

If any cell satisfies:

```cpp
grid[i][j] == 1 && !vis[i][j]
```

then that fresh orange was never infected.

Return `-1`.

### Step 5: Return the answer

If every fresh orange has been visited, return the maximum infection time.

---

## 9. Optimal Pseudocode

```
function orangesRotting(grid):

    n = number of rows
    m = number of columns

    ans = 0

    create visited[n][m] initialized to false
    create empty queue

    for i from 0 to n-1:

        for j from 0 to m-1:

            if grid[i][j] == 2:

                queue.push((i, j, 0))

    while queue is not empty:

        (i, j, time) = queue.front()
        queue.pop()

        ans = max(ans, time)

        for each of the four neighbours (ni, nj):

            if neighbour is inside the grid
               AND grid[ni][nj] == 1
               AND visited[ni][nj] == false:

                queue.push((ni, nj, time + 1))
                visited[ni][nj] = true

    for every cell (i, j):

        if grid[i][j] == 1
           AND visited[i][j] == false:

            return -1

    return ans
```

---

## 10. C++ Implementation

```cpp
class Solution {
public:
    int orangesRotting(vector<vector<int>>& grid) {
        int n = grid.size();
        int m = grid[0].size();
        int ans = 0;

        vector<vector<bool>> vis(
            n, vector<bool>(m, false)
        );

        queue<pair<pair<int,int>,int>> q;

        // Insert all initially rotten oranges
        // with infection time 0.

        for(int i = 0; i < n; i++){
            for(int j = 0; j < m; j++){
                if(grid[i][j] == 2){
                    q.push({{i,j},0});
                }
            }
        }

        // Multi-Source BFS

        while(q.size() > 0){

            int i = q.front().first.first;
            int j = q.front().first.second;
            int time = q.front().second;

            q.pop();

            ans = max(ans,time);

            // Up

            if(i-1 >= 0 &&
               !vis[i-1][j] &&
               grid[i-1][j] == 1){

                q.push({{i-1,j},time+1});
                vis[i-1][j] = true;
            }

            // Down

            if(i+1 < n &&
               !vis[i+1][j] &&
               grid[i+1][j] == 1){

                q.push({{i+1,j},time+1});
                vis[i+1][j] = true;
            }

            // Left

            if(j-1 >= 0 &&
               !vis[i][j-1] &&
               grid[i][j-1] == 1){

                q.push({{i,j-1},time+1});
                vis[i][j-1] = true;
            }

            // Right

            if(j+1 < m &&
               !vis[i][j+1] &&
               grid[i][j+1] == 1){

                q.push({{i,j+1},time+1});
                vis[i][j+1] = true;
            }
        }

        // Check whether any fresh orange
        // remains uninfected.

        for(int i = 0; i < n; i++){
            for(int j = 0; j < m; j++){

                if(grid[i][j] == 1 &&
                   !vis[i][j]){

                    return -1;
                }
            }
        }

        return ans;
    }
};
```

---

## 11. Detailed Dry Run

### Input

```
2 1 1
1 1 0
0 1 1
```

Initial visited matrix:

```
F F F
F F F
F F F
```

Initial queue:

```
[((0,0),0)]
```

Initial answer:

```
ans = 0
```

### Iteration 1

Process `(0,0)` at time `0`.

Fresh neighbours:

- `(1,0)`
- `(0,1)`

Mark both visited and insert with time `1`.

Queue:

```
[((1,0),1), ((0,1),1)]
```

Answer: `0`

### Iteration 2

Process `(1,0)` at time `1`.

Infect `(1,1)` at time `2`.

Queue:

```
[((0,1),1), ((1,1),2)]
```

Answer: `1`

### Iteration 3

Process `(0,1)` at time `1`.

The cell `(1,1)` is already visited.

Infect `(0,2)` at time `2`.

Queue:

```
[((1,1),2), ((0,2),2)]
```

Answer: `1`

### Iteration 4

Process `(1,1)` at time `2`.

Infect `(2,1)` at time `3`.

Queue:

```
[((0,2),2), ((2,1),3)]
```

Answer: `2`

### Iteration 5

Process `(0,2)` at time `2`.

No unvisited fresh neighbours exist.

Queue:

```
[((2,1),3)]
```

Answer: `2`

### Iteration 6

Process `(2,1)` at time `3`.

Infect `(2,2)` at time `4`.

Queue:

```
[((2,2),4)]
```

Answer: `3`

### Iteration 7

Process `(2,2)` at time `4`.

No unvisited fresh neighbours exist.

Queue becomes empty.

Answer: `4`

### Final Visited Matrix

```
F T T
T T F
F T T
```

All originally fresh oranges are visited.

Therefore:

```
Answer = 4
```

### Infection Timeline

The following grids represent the conceptual infection state. The actual implementation preserves the original grid and records infections using the visited matrix.

```
Minute 0       Minute 1       Minute 2

2 1 1          2 2 1          2 2 2
1 1 0          2 1 0          2 2 0
0 1 1          0 1 1          0 1 1


Minute 3       Minute 4

2 2 2          2 2 2
2 2 0          2 2 0
0 2 1          0 2 2
```

---

## 12. Why Multi-Source BFS Instead of DFS?

DFS explores one path deeply before exploring other paths.

Therefore, the first time DFS reaches a node does not necessarily represent its minimum infection time.

BFS explores nodes in increasing order of distance.

Multi-Source BFS additionally ensures that every initial rotten orange starts spreading at the same time.

| BFS | DFS |
|---|---|
| Level-wise traversal | Depth-wise traversal |
| Finds shortest distance in unweighted graphs | Does not guarantee shortest distance |
| Naturally models simultaneous infection | Explores individual paths |
| Suitable for this problem | Not suitable as a direct replacement |

---

## 13. Correctness Explanation

### Claim 1: All initial rotten oranges start at time zero

Every cell containing `2` is inserted into the queue before BFS begins.

Therefore, all initial infection sources are considered simultaneously.

### Claim 2: Every discovered fresh orange receives its minimum infection time

BFS processes queue elements in non-decreasing order of infection time.

If an orange is reached from a cell infected at time `t`, it becomes infected at time `t + 1`.

Because BFS explores shorter distances first, the first discovery of an orange gives its minimum infection time from any initial rotten orange.

### Claim 3: Every fresh orange is processed at most once

Whenever a fresh orange is inserted into the queue, it is immediately marked visited.

All future attempts to enqueue that orange fail the visited condition.

Therefore, duplicate processing is prevented.

### Claim 4: Unvisited fresh oranges are unreachable

BFS explores every fresh orange reachable from any initial rotten orange through valid adjacent cells.

If a fresh orange remains unvisited after BFS, no valid infection path exists to it.

Therefore, returning `-1` is correct.

### Conclusion

If every fresh orange is reachable, the maximum of their minimum infection times represents the earliest time at which all oranges become rotten.

Hence, the algorithm returns the correct answer.

---

## 14. Complexity Analysis

Let:

```
n = number of rows
m = number of columns
N = n × m
```

### Time Complexity: O(n × m)

Initial traversal:

```
O(n × m)
```

BFS:

Each orange is inserted into the queue at most once.

For each orange, four neighbours are checked.

```
O(4 × n × m)
```

Final traversal:

```
O(n × m)
```

Total:

```
O(n × m) + O(4 × n × m) + O(n × m)

= O(n × m)
```

### Auxiliary Space Complexity: O(n × m)

Visited matrix:

```
O(n × m)
```

BFS queue in the worst case:

```
O(n × m)
```

Total:

```
O(n × m)
```

---

## 15. Edge Cases

| Input | Expected Output | Explanation |
|---|---:|---|
| `[[0]]` | 0 | No oranges |
| `[[2]]` | 0 | Already rotten |
| `[[1]]` | -1 | No infection source |
| `[[0,2]]` | 0 | No fresh oranges |
| `[[2,1]]` | 1 | One adjacent fresh orange |
| `[[2,1,1]]` | 2 | Sequential infection |
| `[[2,1,2]]` | 1 | Multiple infection sources |
| `[[2,0,1]]` | -1 | Fresh orange is unreachable |
| `[[2,2],[2,2]]` | 0 | All oranges already rotten |
| `[[1,1],[1,1]]` | -1 | All fresh, no rotten source |

---

## 16. Alternative Implementations and Optimizations

### Optimization 1: Direction Arrays

Instead of writing four separate conditions, we can use direction arrays.

```cpp
int dr[] = {-1, 1, 0, 0};
int dc[] = {0, 0, -1, 1};

for(int k = 0; k < 4; k++){

    int ni = i + dr[k];
    int nj = j + dc[k];

    if(ni >= 0 && ni < n &&
       nj >= 0 && nj < m &&
       grid[ni][nj] == 1 &&
       !vis[ni][nj]){

        vis[ni][nj] = true;
        q.push({{ni,nj},time+1});
    }
}
```

Benefits:

- Less repetitive code.
- Easier to maintain.
- Reusable in other grid-based problems.
- Same time and space complexity.

### Optimization 2: Use the grid as a visited matrix

Instead of maintaining a separate visited matrix, convert every newly discovered fresh orange into a rotten orange.

```cpp
grid[ni][nj] = 2;
```

This simultaneously records infection and prevents duplicate processing.

The final check becomes:

```cpp
if(grid[i][j] == 1){
    return -1;
}
```

This removes the additional visited matrix.

However, the overall auxiliary space complexity remains `O(n × m)` because of the BFS queue.

My current implementation preserves the original grid, which is also a valid optimal solution.

### Optimization 3: Maintain a fresh orange count

Count all fresh oranges during initialization.

Whenever a fresh orange is infected, decrement the count.

After BFS:

```cpp
return fresh == 0 ? ans : -1;
```

This eliminates the final grid traversal, although the asymptotic time complexity remains unchanged.

### Alternative: Level-wise BFS

Instead of storing time with every queue element, process the queue level by level using its current size.

Each complete infection level represents one minute.

Care must be taken to avoid counting an extra minute when no new infection occurs.

---

## 17. Mistakes and Personal Learnings

### Mistake 1: Forgot to mark visited cells

In my initial implementation, I created a visited matrix and checked it before inserting fresh oranges into the queue.

However, I forgot to update the visited matrix.

Incorrect implementation:

```cpp
if(!vis[ni][nj] && grid[ni][nj] == 1){

    q.push({{ni,nj},time+1});
}
```

This could cause adjacent fresh oranges to repeatedly enqueue each other, resulting in infinite traversal or TLE.

Corrected implementation:

```cpp
if(!vis[ni][nj] && grid[ni][nj] == 1){

    q.push({{ni,nj},time+1});
    vis[ni][nj] = true;
}
```

**Learning:** Mark a node as visited immediately when it is discovered and enqueued.

### Mistake 2: Incorrect final infection check

Initially, my final traversal only checked:

```cpp
if(grid[i][j] == 1){
    return -1;
}
```

However, my implementation did not modify the original grid.

Therefore, even successfully infected oranges would still contain the value `1`.

I corrected the condition to:

```cpp
if(grid[i][j] == 1 && !vis[i][j]){
    return -1;
}
```

**Learning:** The final answer must be calculated using the same state representation that is updated during the algorithm.

### What I did correctly

- Implemented the Multi-Source BFS structure.
- Inserted all initial rotten oranges into the queue.
- Stored coordinates and infection time together.
- Implemented correct boundary checks.
- Calculated the maximum infection time.
- Fixed the visited-state management.
- Preserved the original input grid.

### Main Takeaway

Whenever I introduce a state variable or data structure, I should ask:

1. When is it initialized?
2. When is it checked?
3. When is it updated?
4. How does it affect the final answer?

---

## 18. Reusable Multi-Source BFS Template

```cpp
queue<pair<pair<int,int>,int>> q;

vector<vector<bool>> vis(
    n, vector<bool>(m, false)
);

int dr[] = {-1, 1, 0, 0};
int dc[] = {0, 0, -1, 1};

// Insert all initial sources.

for(int i = 0; i < n; i++){
    for(int j = 0; j < m; j++){

        if(isSource(i,j)){

            vis[i][j] = true;
            q.push({{i,j},0});
        }
    }
}

// Perform BFS.

while(!q.empty()){

    int i = q.front().first.first;
    int j = q.front().first.second;
    int dist = q.front().second;

    q.pop();

    for(int k = 0; k < 4; k++){

        int ni = i + dr[k];
        int nj = j + dc[k];

        if(ni >= 0 && ni < n &&
           nj >= 0 && nj < m &&
           !vis[ni][nj] &&
           canVisit(ni,nj)){

            vis[ni][nj] = true;

            q.push({{ni,nj},dist+1});
        }
    }
}
```

`isSource()` and `canVisit()` are problem-specific placeholder conditions that must be implemented according to the question.

---

## 19. Related Problems

| Problem | Difficulty | Concept |
|---|---|---|
| [733. Flood Fill](https://leetcode.com/problems/flood-fill/) | Easy | Basic grid traversal |
| [200. Number of Islands](https://leetcode.com/problems/number-of-islands/) | Medium | Connected components |
| [542. 01 Matrix](https://leetcode.com/problems/01-matrix/) | Medium | Multi-Source BFS |
| [1162. As Far from Land as Possible](https://leetcode.com/problems/as-far-from-land-as-possible/) | Medium | Multi-Source BFS |
| [1765. Map of Highest Peak](https://leetcode.com/problems/map-of-highest-peak/) | Medium | Multi-Source BFS |
| [1091. Shortest Path in Binary Matrix](https://leetcode.com/problems/shortest-path-in-binary-matrix/) | Medium | Shortest path in grid |
| [1926. Nearest Exit from Entrance in Maze](https://leetcode.com/problems/nearest-exit-from-entrance-in-maze/) | Medium | Grid BFS |
| [417. Pacific Atlantic Water Flow](https://leetcode.com/problems/pacific-atlantic-water-flow/) | Medium | Reverse graph traversal |

Recommended next problem: **542. 01 Matrix**

---

## 20. Revision Checklist

- [ ] Explain why Multi-Source BFS is required.
- [ ] Explain why all initial sources have time zero.
- [ ] Implement BFS without referring to the solution.
- [ ] Explain why visited marking happens during enqueue.
- [ ] Explain why the first discovery gives minimum infection time.
- [ ] Explain why the maximum infection time is the answer.
- [ ] Handle unreachable fresh oranges.
- [ ] Implement using direction arrays.
- [ ] Implement without a separate visited matrix.
- [ ] Implement using level-wise BFS.
- [ ] Solve a similar Multi-Source BFS problem independently.

---

## 21. Quick Revision Summary

**Pattern:** Multi-Source BFS

**Core idea:** Insert all initial rotten oranges into a queue with time zero and spread infection to unvisited fresh neighbours.

**State:** `(row, column, infectionTime)`

**Transition:** Infect valid adjacent fresh oranges at `time + 1`.

**Visited rule:** Mark immediately when enqueueing.

**Answer:** Maximum infection time.

**Failure condition:** Any originally fresh orange remains unvisited.

**Time Complexity:** `O(n × m)`

**Space Complexity:** `O(n × m)`