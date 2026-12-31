class Solution {
  public:
    vector<int> dijkstra(vector<vector<vector<int>>> &adj, int src) {
        // Code here
        int n = adj.size();
        vector<int>dist(n,INT_MAX);
        
        priority_queue< pair<int,int>,vector<pair<int,int>>,greater<pair<int,int>> >pq;
        dist[src]=0;
        
        pq.push({0,src});
        
        while(!pq.empty()){
            
            int d = pq.top().first;
            int node= pq.top().second;
            
            pq.pop();
            
            if(d>dist[node]) continue;
            
            for(auto it:adj[node]){
                
                int v = it[0];
                int wt = it[1];
                
               
                
                if(d+wt<dist[v]){
                    
                    dist[v]=d+wt;
                    pq.push({dist[v],v});
                    
                }
            }
        }
        
        return dist;
        
    }
};