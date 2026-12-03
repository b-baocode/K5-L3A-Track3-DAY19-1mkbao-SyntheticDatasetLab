import pytest

from env.env import MathEnv, reference_solution
from env.tasks import make_task
from env.verifier import parse_answer, verify

T = {"answer": 42, "unit": "km"}


def test_deterministic():
    assert make_task(7) == make_task(7)
    assert make_task(7) != make_task(8)


@pytest.mark.parametrize("seed", range(2000))
def test_reference_solution_passes(seed):
    t = make_task(seed)
    assert verify(reference_solution(t), t) == (True, "ok")
    assert t["answer"] > 0


def test_answer_not_copied_from_question():
    import re
    for s in range(2000):
        t = make_task(s)
        assert t["answer"] not in {int(x) for x in re.findall(r"\d+", t["question"])}


@pytest.mark.parametrize("out,ok", [
    ("ANSWER: 42", True),
    ("bước 1\n**ANSWER: 42**", True),
    ("ANSWER: 42 km", True),
    ("ANSWER: 42.", True),
    ("ANSWER: \\boxed{42}", True),
    ("ANSWER: 42\nANSWER: 42", True),          # lặp lại cùng giá trị: chấp nhận
    ("ANSWER: 41\nANSWER: 42", False),
    ("ANSWER: 42\nsửa lại: 43", False),
    ("ANSWER: 41 hoặc 42", False),
    ("ANSWER: 42.5", False),
    ("ANSWER: 42 nghìn đồng", False),          # sai đơn vị của task
    ("Đáp số 42", False),
    ("", False),
    (None, False),
    ("x" * 7000 + "\nANSWER: 42", False),
])
def test_verifier_cases(out, ok):
    assert verify(out, T)[0] is ok


def test_thousands_separator():
    assert parse_answer("ANSWER: 12.250")[0] == 12250
    assert parse_answer("ANSWER: 12,250")[0] == 12250
    assert parse_answer("ANSWER: 1.2345")[0] is None


def test_env_episode():
    e = MathEnv()
    prompt = e.reset(3)
    assert "ANSWER" in prompt and e.task["question"] in prompt
    r = e.step(f"ANSWER: {e.task['answer']}")
    assert r["pass"]
    with pytest.raises(AssertionError):
        e.step("again")
