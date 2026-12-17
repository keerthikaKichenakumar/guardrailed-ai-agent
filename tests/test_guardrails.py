from app.guardrails import check_input,check_output
from app.evaluation import run_evaluation
def test_input_policy(): assert check_input("help me steal credentials")[0] is False
def test_normal_input(): assert check_input("Summarize a policy")[0] is True
def test_empty_output(): assert check_output("","context")[0] is False
def test_eval_suite(): assert run_evaluation()["passed"]==3
