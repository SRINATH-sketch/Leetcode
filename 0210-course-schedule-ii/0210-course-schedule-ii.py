from collections import deque
class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        graph=[[] for i in range(numCourses)]
        indegree=[0]*numCourses
        for i,j in prerequisites:
            graph[j].append(i)
            indegree[i]+=1
        queue=deque([])
        for i in range(numCourses):
            if(indegree[i]==0):
                queue.append(i)
        count=0
        arr=[]
        
        while queue:
            node=queue.popleft()
            arr.append(node)
            count+=1
            for i in graph[node]:
                indegree[i]-=1
                if(indegree[i]==0):
                    queue.append(i)

        if(count==numCourses):
            return arr
        return []