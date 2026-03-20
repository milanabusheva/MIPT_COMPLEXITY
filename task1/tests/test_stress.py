import test_function
import tempfile
import os
import pytest
import random

from task1 import SatSolver, ParseSat


def GenerateFile() -> str:
    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as tmp:
        cnt_vars = random.randint(1, 100)
        cnt_brackets = random.randint(1, cnt_vars * 3)
        tmp.write(f"{cnt_vars} {cnt_brackets}\n")
        for i in range(cnt_brackets):
            all_values = [i for i in range(1, cnt_vars + 1)] + [-i for i in range(1, cnt_vars + 1)]
            tmp.write(f"{random.choice(all_values)} {random.choice(all_values)} {random.choice(all_values)}\n")
        tmp.flush()
    return tmp.name

def test_stress():
    iters = 500
    cnt_passed = 0
    for i in range(iters):
        filename = GenerateFile()
        res = test_function.file_testing(filename)
        if res == 0:
            with open(filename, 'r') as file:
                print(file.read())
            print(SatSolver(*ParseSat(filename)))
            os.unlink(filename)
            pytest.fail(f"ERROR: the test {i} failed, SAT is not completed!")
        elif res == 1:
            cnt_passed += 1
        os.unlink(filename)
    print(f"Stress tests passed! Count of tests : {cnt_passed}\n")
