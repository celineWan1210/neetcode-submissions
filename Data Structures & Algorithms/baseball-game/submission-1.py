class Solution:
    def calPoints(self, operations: List[str]) -> int:
        score = []
        res = 0
        i = 0
        while i < len(operations):
            if operations[i] == "+":
                res += score[len(score)-1] + score[len(score)-2]
                score.append(score[len(score)-1] + score[len(score)-2])
            elif operations[i] == "D":
                res += score[len(score)-1] * 2
                score.append(score[len(score)-1] * 2)
            elif operations[i] == "C":
                res -= score.pop()
            else:
                res += int(operations[i])
                score.append(int(operations[i]))
            
            i += 1
        return res