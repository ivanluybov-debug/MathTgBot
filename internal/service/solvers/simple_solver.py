"""
2 + 7 * 3 + 4 / 2 - 6
1 + 2 + 3 + 4 * 5 + 6 - 7
1 + 2 + 3 + 20 + 6 - 7

"""


class SimpleSolver:
    def __init__(self):
        pass

    def solve(self, problem: list[str]):
        problem = self._search_private_op(problem)
        result = int(problem[0])
        for i in range(1, len(problem), 2):
            if problem[i] == "+":
                result = result + int(problem[i + 1])
            if problem[i] == "-":
                result = result - int(problem[i + 1])

        return str(result)

    def _search_private_op(self, ask: list[str]):
        i = 1
        while i < len(ask):
            if ask[i] == "*":
                left = int(ask[i - 1])
                right = int(ask[i + 1])
                ask = ask[: i - 1] + [str(left * right)] + ask[i + 2 :]
            elif ask[i] == "/":
                left = int(ask[i - 1])
                right = int(ask[i + 1])
                ask = ask[: i - 1] + [str(left // right)] + ask[i + 2 :]
            else:
                i += 2

        return ask
