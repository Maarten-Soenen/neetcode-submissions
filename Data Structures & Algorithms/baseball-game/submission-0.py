class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = []
        for i, operation in enumerate(operations):
            if operation == "+":
                record += [record[-1] + record[-2]]
            elif operation == "D":
                record += [2 * record[-1]]
            elif operation == "C":
                record.pop()
            else:
                record += [int(operation)]
        return sum(record)

            



        