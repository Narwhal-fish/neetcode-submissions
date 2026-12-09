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
            
            n -= 1
            if e[1] not in group:
                group[e[1]] = e[0]
            elif find(e[1]) != find(e[0]):
                group[find(e[1])] = group[find(e[0])]
            else:
                return False
        
        return n == 1 