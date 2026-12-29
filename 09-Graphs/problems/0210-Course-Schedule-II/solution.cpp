class Solution {
public:
    vector<int> findOrder(int numCourses, vector<vector<int>>& prerequisites) {
        
        int n=numCourses;
        vector<vector<int>> adj(n);
        vector<int> indegree(n,0);

        for(auto it:prerequisites){
            int a =it[0];
            int b= it[1];

            adj[b].push_back(a);
            indegree[a]++;
        }

        queue<int>q;
        vector<int>ans;

        for(int i=0;i<n;i++){
            if(indegree[i]==0) q.push(i);
        }

        while(!q.empty()){
            int node = q.front();
            q.pop();

            for(auto it:adj[node]){
                indegree[it]--;
                if(indegree[it]==0) q.push(it);
            }

           ans.push_back(node);
        }

        if(ans.size()!=n) return {};
        return ans;

    }
};