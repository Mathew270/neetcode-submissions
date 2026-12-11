class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adjList = {i : [] for i in range(numCourses)}
        indegree = [0] * numCourses

        # edges (pre -> course)
        for course, pre in prerequisites:
            adjList[pre].append(course)
            indegree[course] += 1

        q = deque()
        res = []

        for course in range(numCourses):
            if indegree[course] == 0:
                q.append(course)

        while q:
            pre = q.popleft()
            res.append(pre)

            for nbr in adjList[pre]:
                indegree[nbr] -= 1

                if indegree[nbr] == 0:
                    q.append(nbr)

        return res if len(res) == numCourses else []


        
