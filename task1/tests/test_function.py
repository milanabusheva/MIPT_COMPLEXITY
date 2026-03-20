from task1 import ParseSat, SatSolver
from task1 import CheckSat

def file_testing(filename : str) -> int:
    # 0 means fail
    # 1 means passed
    # 2 means no solution - incorrect test
    cnt_vars, cnt_brackets, brackets = ParseSat(filename)
    result = SatSolver(cnt_vars, cnt_brackets, brackets)
    if len(result) == 0:
        # no solution
        return 2
    return CheckSat(cnt_brackets, brackets, result)
