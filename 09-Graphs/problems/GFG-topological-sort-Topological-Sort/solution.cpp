class Solution {
  public:
    void dfs(int u,vector<bool> &vis, stack<int> &st,vector<vector<int>>& adj){
        
        vis[u]=true;
        
        for(int v:adj[u]){
            if(!vis[v]){
                dfs(v,vis,st,adj);
            }
        }
        
        st.push(u);
    }
    
    vector<int> topoSort(vector<vector<int>>& adj) {
        // code here
        int n=adj.size();
        stack<int>st;
        vector<bool> vis(n,false);
        
        for(int i=0;i<n;i++){
            if(!vis[i]){
                dfs(i,vis,st,adj);
            }
        }
        
        vector<int> ans;
        
        while(!st.empty()){
            ans.push_back(st.top());
            st.pop();
        }
        
        return ans;
    }
};