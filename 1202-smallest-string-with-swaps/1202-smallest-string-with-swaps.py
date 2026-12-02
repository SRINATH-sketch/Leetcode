class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)

        graph = [[] for i in range(n)]

        for i, j in pairs:
            graph[i].append(j)
            graph[j].append(i)

        visited = [False] * n

        def dfs(node, group):
            visited[node] = True
            group.append(node)

            for next_node in graph[node]:
                if not visited[next_node]:
                    dfs(next_node, group)

        ans = list(s)

        for i in range(n):

            if not visited[i]:

                group = []

                dfs(i, group)

                chars = []

                for index in group:
                    chars.append(s[index])

                chars.sort()

                group.sort()

                for j in range(len(group)):
                    ans[group[j]] = chars[j]

        return "".join(ans)