class Solution {
  public:
    vector<int> dijkstra(vector<vector<vector<int>>> &adj, int src) {
        // Code here
        
        int n=adj.size();
        vector<int> dist(n,INT_MAX);
        
        set<pair<int,int>>st;
        
        
        dist[src]=0;
        
        st.insert({0,src});
        
        while(!st.empty()){
            
            auto &it = *st.begin();
            int d = it.first;
            int node = it.second;
            
            st.erase(it);
            
            
            if(d>dist[node]) continue;
            
            for(auto adjNode: adj[node]){
                
                int v=adjNode[0];
                int wt=adjNode[1];
                
                if(d+wt<dist[v]){
                    
                    if(dist[v]!= INT_MAX) st.erase({dist[v],v});
                    
                    dist[v]=d+wt;
                    st.insert({dist[v],v});
                }
                
            }
        }
        
        return dist;
    }
};