import json

import pytest

from sic_smolagents import sic_tools


@pytest.fixture(scope="module")
def tools():
    with sic_tools() as collection:
        yield {t.name: t for t in collection.tools}


def test_all_tools_exposed(tools):
    expected = {
        "sic_config", "sic_quote", "sic_post_task", "sic_assign_worker", "sic_resolve",
        "sic_claim", "sic_submit", "sic_accept", "sic_dispute", "sic_refund",
        "sic_cancel", "sic_finalize", "sic_read_task", "sic_preview_resolve", "sic_list_tasks",
    }
    assert expected <= set(tools), sorted(set(tools))


def test_read_only_by_default(tools):
    cfg = tools["sic_config"]()
    cfg = json.loads(cfg) if isinstance(cfg, str) else cfg
    assert cfg["chainId"] == 8453
    assert cfg["writesEnabled"] is False
    assert cfg["signer"] is None


def test_list_tasks_reads_chain(tools):
    tasks = tools["sic_list_tasks"]()
    tasks = json.loads(tasks) if isinstance(tasks, str) else tasks
    assert isinstance(tasks, list)
    assert tasks and {"id", "status", "amountUsdc"} <= set(tasks[0])
