#include <functional>
#include <limits>
#include <queue>
#include <utility>
#include <vector>
// Valid 0-based source/neighbors, all weights nonnegative.
// Distances must fit below LLONG_MAX. Unreachable = LLONG_MAX.
// O((V+E) log(E+1)) time for this lazy heap implementation.
using Edge = std::pair<int, long long>; // neighbor, weight
std::vector<long long> dijkstra(const std::vector<std::vector<Edge>>& adj, int src) {
    const long long INF = std::numeric_limits<long long>::max();
    std::vector<long long> d(adj.size(), INF);
    using Item = std::pair<long long,int>;
    std::priority_queue<Item, std::vector<Item>, std::greater<Item>> pq;
    d[src] = 0;
    pq.emplace(0, src);
    while (!pq.empty()) {
        auto [du,u] = pq.top(); pq.pop();
        if (du != d[u]) continue;
        for (auto [v,w] : adj[u]) {
            if (w < 0 || w > INF-du) continue;
            if (du+w < d[v]) {
                d[v] = du+w;
                pq.emplace(d[v],v);
            }
        }
    }
    return d;
}
