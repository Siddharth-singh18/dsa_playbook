class Solution {
public:
    bool dfs(int u,vector<int> &vis,stack<int> &s,vector<vector<int>> &adj){
        vis[u]=1;

        for(auto it:adj[u]){

            if(vis[it]==1)  return true;
            
            if(vis[it]==0){
                if(dfs(it,vis,s,adj)) return true;
            }
        }

        vis[u]=2;
        s.push(u);

        return false;
    }

    vector<int> findOrder(int numCourses, vector<vector<int>>& prerequisites) {
        
        int n=numCourses;
        vector<vector<int>>adj(n);

        for(auto it:prerequisites){
            int a = it[0];
            int b = it[1];

            adj[b].push_back(a);
        }

        vector<int>vis(n,0);
        stack<int>s;

        for(int i=0;i<n;i++){
            if(vis[i]==0){
                if(dfs(i,vis,s,adj)) return {};
            }
        }

        vector<int>ans;

        while(!s.empty()){
            ans.push_back(s.top());
            s.pop();
        }

        return ans;
    }
};