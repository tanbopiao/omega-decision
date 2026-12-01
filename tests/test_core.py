from omega_decision.core import propose, weigh, verdict, reset


def test_weigh_ranks_by_weight():
    reset()
    propose("甲", 3.0, "稳")
    propose("乙", 5.0, "快")
    assert weigh([])["ranking"][0] == "乙"


def test_constraint_excludes():
    reset()
    propose("丙", 9.0, "险")
    propose("丁", 1.0, "稳")
    r = weigh(constraints=["丙"])
    assert r["ranking"] == ["丁"] and "丙" in r["excluded"]


def test_verdict_traced():
    reset()
    propose("戊", 2.0, "m")
    v = verdict("戊")
    assert v["ok"] and v["seq"] >= 1
