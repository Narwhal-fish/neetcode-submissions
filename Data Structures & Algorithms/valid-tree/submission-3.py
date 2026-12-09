class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        group = {}

        def find(i):
            if i == group[i]:
                return i
            group[i] = find(group[i])
            return group[i]

        for e in edges:
            if e[0] not in group:
                group[e[0]] = e[0]
            
            if e[1] not in group:
                group[e[1]] = e[0]
            elif find(e[1]) != find(e[0]):
                group[find(e[1])] = group[find(e[0])]

            else:
                return False

        g = None
        for k in group.keys():
            if g is None:
                g = find(group[k])
            elif g != find(group[k]):
                return False
            

        return True if len(group) == n or n == 1 else False