from task1 import milp_sat_solver, sat_parser

print(milp_sat_solver.SatSolver(*sat_parser.ParseSat('tests/SAT/sat-20.txt')))


