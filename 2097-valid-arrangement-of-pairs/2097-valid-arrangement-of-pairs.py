
class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:

        graph = {}
        indegree = {}
        outdegree = {}

        for u, v in pairs:
            graph.setdefault(u, []).append(v)

            outdegree[u] = outdegree.get(u, 0) + 1
            indegree[v] = indegree.get(v, 0) + 1

        start = pairs[0][0]

        for node in graph:
            if outdegree.get(node, 0) - indegree.get(node, 0) == 1:
                start = node
                break

        result = []

        def dfs(node):
            while graph.get(node):
                next_node = graph[node].pop()
                dfs(next_node)

            result.append(node)

        dfs(start)

        result.reverse()

        ans = []

        for i in range(len(result) - 1):
            ans.append([result[i], result[i + 1]])

        return ans
