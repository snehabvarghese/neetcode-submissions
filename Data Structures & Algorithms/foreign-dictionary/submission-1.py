from collections import deque
class Solution:
    def toposort(self,adj,words,chars):
        topo=[]
        q=deque()
        indegree=[0]*26
        for i in chars:
            for j in adj[i]:
                indegree[j]+=1
        for i in (chars):
            if indegree[i]==0:
                q.append(i)
        while q:
            value=q.popleft()
            topo.append(value)
            for nei in adj[value]:
                
                indegree[nei]-=1
                if indegree[nei]==0:
                    q.append(nei)
        if len(topo)==len(chars):
            return topo
        else:
            return []
        
    def foreignDictionary(self, words: List[str]) -> str:
        adj=[[] for _ in range(26)]
        chars=set()
        for word in words:
            for ch in word:
                chars.add(ord(ch)-ord('a'))
        for i in range(len(words)-1):
            s1=words[i]
            s2=words[i+1]
            if len(s1) > len(s2) and s1.startswith(s2):
                return ""
            l=min(len(s1),len(s2))
            for j in range(l):
                if s1[j]!=s2[j]:
                    adj[ord(s1[j])-ord("a")].append(ord(s2[j])-ord("a"))
                    break
        topo=self.toposort(adj,words,chars)
        if not topo:
            return ""

        ans = ""

        for i in topo:
            ans += chr(i + ord('a'))

        return ans
            
        

        