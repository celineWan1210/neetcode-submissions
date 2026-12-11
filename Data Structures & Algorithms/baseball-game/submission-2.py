class Solution:
    def calPoints(self, operations: List[str]) -> int:
        score = []
        i = 0
        while i < len(operations):
            if operations[i] == "+":
                score.append(score[len(score)-1] + score[len(score)-2])
            elif operations[i] == "D":
                score.append(score[len(score)-1] * 2)
            elif operations[i] == "C":
                score.pop()
            else:
                score.append(int(operations[i]))
            
            i += 1
        return sum(score)