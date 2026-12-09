class Solution:
    def calPoints(self, operations: List[str]) -> int:
        scores = []
        for op in operations:
            if op == '+':
                a = scores[-1]
                b = scores[-2]
                scores.append(a+b)
            elif op == 'D':
                scores.append(2*scores[-1])
            elif op == 'C':
                scores.pop()
            else:
                scores.append(int(op))
        print(scores)
        return sum(scores)