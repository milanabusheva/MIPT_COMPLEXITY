from ortools.linear_solver import pywraplp


def SatSolver(cnt_vars: int, cnt_brackets: int, brackets: list) -> list:
    # (x, y, z)
    # var in {0, 1}
    # if var in bracket -> the value is var
    # if ¬var in bracket -> the value is 1 - var
    # constraint is: x + y + z >= 1
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        raise RuntimeError("ERROR: Solver can't be created!")

    solver_vars = []
    for i in range(cnt_vars):
        solver_vars.append(solver.IntVar(0, 1, str(i + 1)))

    for bracket in brackets:
        cnt_negative = 0
        coefs = [1, 1, 1]
        for i in range(3):
            if bracket[i] < 0:
                coefs[i] = -1
                cnt_negative += 1
        solver.Add(cnt_negative + sum(coefs[i] * solver_vars[abs(bracket[i]) - 1] for i in range(3)) >= 1)

    solver.Maximize(0)

    status = solver.Solve()
    if status == pywraplp.Solver.OPTIMAL:
        return [int(solver_vars[i].solution_value()) for i in range(cnt_vars)]

    # no solution
    return []

