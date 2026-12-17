from collections import defaultdict

class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        link = defaultdict(list)
        n = len(words)
        letter = set(words[0])
        letter.add("")
        degrees = {}
        
        for i in range(1, n):
            letter.update(words[i])
            c = 0
            word1Len, word2Len = len(words[i-1]), len(words[i])
            while c < word1Len and c < word2Len and words[i-1][c] == words[i][c]:
                c += 1
            if not c < word1Len:
                link[""].append(words[i][c])
                degrees[words[i][c]] = degrees.get(words[i][c], 0) + 1
            elif not c < word2Len:
                link[words[i-1][c]].append("")
                degrees[""] = degrees.get("", 0) + 1
            else:
                link[words[i-1][c]].append(words[i][c])
                degrees[words[i][c]] = degrees.get(words[i][c], 0) + 1

        print(link, letter, degrees)
        ret = ""

        while letter:
            tmp = set(letter)
            found = False
            for l in letter:
                if l not in degrees or degrees[l] == 0:
                    ret += l
                    found = True
                    tmp.remove(l)
                    if l in link :
                        for neighbor in link[l]:
                            degrees[neighbor] -= 1
                    
            letter = tmp
            if not found:
                return ""

        

        return ret
