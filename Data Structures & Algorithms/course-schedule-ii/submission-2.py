class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = {i: [] for i in range(numCourses)}

        for a, b in prerequisites:
            graph[b].append(a)

        visited = set()
        path = set()
        order = []

        def dfs(course):
            if course in path:
                return False

            if course in visited:
                return True
            
            path.add(course)

            for neighbor in graph[course]:
                if not dfs(neighbor) :
                    return False
            order.insert(0, course)

            path.remove(course)

            visited.add(course)

            return True

        for course in range(numCourses):
            if not dfs(course):
                return []
        return order
            

        
            

        


