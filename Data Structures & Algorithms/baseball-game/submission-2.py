class Solution:
    def calPoints(self, operations: List[str]) -> int:
        # Test to see if keeping running total in "score" is better than summing at the end?
        record = []
        score = 0
        for i in operations:
            if i == "+":
                score += record[-1] + record[-2]
                record.append(record[-1] + record[-2]) 
            elif i == "D":
                score += 2 * record[-1]
                record.append(2 * record[-1])
            elif i == "C":
                score -= record.pop()
            else:
                score += int(i)
                record.append(int(i))
        return score
