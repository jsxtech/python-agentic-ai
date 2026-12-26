"""Regression tests for offline evaluations and configuration snapshots."""

import pytest

from agent_testing import AgentTesting, AgentVersioning


def test_invalid_criterion_rejected_before_registration():
    suite = AgentTesting()
    with pytest.raises(ValueError, match="excat"):
        suite.add_test("typo", "input", "output", "excat")
    assert not suite.test_cases


def test_each_report_keeps_its_own_results():
    suite = AgentTesting()
    suite.add_test("substring", "hello", "HELLO")
    suite.add_test("case sensitive", "hello", "HELLO", "exact")
    first = suite.run_tests(str)
    second = suite.run_tests(str.upper)

    assert [row["passed"] for row in first["results"]] == [True, False]
    assert [row["passed"] for row in second["results"]] == [True, True]
    assert first["pass_rate"] == "50.0%"
    assert second["pass_rate"] == "100.0%"


def test_version_isolated_from_input_and_loaded_config():
    versions = AgentVersioning()
    config = {"tools": ["search"]}
    versions.save_version("1", config)
    config["tools"].append("edit")
    loaded = versions.load_version("1")
    assert loaded == {"tools": ["search"]}
    loaded["tools"].clear()
    assert versions.load_version("1") == {"tools": ["search"]}
