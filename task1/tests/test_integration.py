import pytest
import test_function

def test_integral_tests():
    print(f"----------------INTEGRAL TESTS----------------")
    for i in range(1, 21):
        if test_function.file_testing(f"tests/SAT/sat-{i}.txt") != 1:
            pytest.fail(f"ERROR: the test {i} failed, SAT is not completed!")
        print(f"PASS test {i}")
    print(f"-----------------------------------------------")