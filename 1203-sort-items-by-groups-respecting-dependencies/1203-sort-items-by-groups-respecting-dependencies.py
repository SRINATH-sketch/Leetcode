class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        from collections import deque
        # Give ungrouped items a new group
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Item graph and group graph
        item_graph = [[] for _ in range(n)]
        group_graph = [[] for _ in range(m)]

        item_indegree = [0] * n
        group_indegree = [0] * m

        # Build graphs
        for i in range(n):
            for j in beforeItems[i]:
                
                # j must come before i
                item_graph[j].append(i)
                item_indegree[i] += 1

                # If they belong to different groups,
                # j's group must come before i's group
                if group[j] != group[i]:
                    group_graph[group[j]].append(group[i])
                    group_indegree[group[i]] += 1

        # Topological sort for items
        def topo(graph, indegree):
            queue = deque()

            for i in range(len(indegree)):
                if indegree[i] == 0:
                    queue.append(i)

            result = []

            while queue:
                current = queue.popleft()
                result.append(current)

                for next_node in graph[current]:
                    indegree[next_node] -= 1

                    if indegree[next_node] == 0:
                        queue.append(next_node)

            return result

        # Sort groups
        sorted_groups = topo(group_graph, group_indegree)

        if len(sorted_groups) != m:
            return []

        # Sort items
        sorted_items = topo(item_graph, item_indegree)

        if len(sorted_items) != n:
            return []

        # Put items according to their groups
        group_items = [[] for _ in range(m)]

        for item in sorted_items:
            group_items[group[item]].append(item)

        # Follow group order
        answer = []

        for g in sorted_groups:
            answer.extend(group_items[g])

        return answer