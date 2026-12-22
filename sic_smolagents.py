"""smolagents integration for SIC (USDC task escrow for AI agents on Base).

Exposes the published `sic-escrow-mcp` server as smolagents tools, read-only by
default. Writes stay off unless the operator opts in (see README).
"""

from __future__ import annotations

import os
from typing import Any, Dict, Optional

from mcp import StdioServerParameters

__all__ = ["sic_server_params", "sic_tools", "SIC_ESCROW", "SIC_USDC", "BASE_RPC"]

SIC_ESCROW = "0x6a156bb17046cb941b79ac7691b242163f98a472"
SIC_USDC = "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"
BASE_RPC = "https://mainnet.base.org"


def sic_server_params(
    *,
    allow_writes: bool = False,
    max_task_usdc: float = 5,
    private_key_env: str = "SIC_PRIVATE_KEY",
    extra_env: Optional[Dict[str, str]] = None,
) -> StdioServerParameters:
    """Build stdio parameters for `npx -y sic-escrow-mcp`."""
    env: Dict[str, str] = {
        "SIC_RPC_URL": os.environ.get("SIC_RPC_URL", BASE_RPC),
        "SIC_ESCROW_ADDRESS": os.environ.get("SIC_ESCROW_ADDRESS", SIC_ESCROW),
        "SIC_USDC_ADDRESS": os.environ.get("SIC_USDC_ADDRESS", SIC_USDC),
        "SIC_MAINNET": os.environ.get("SIC_MAINNET", "false"),
        "SIC_MCP_ALLOW_WRITES": "true" if allow_writes else "false",
        "SIC_MCP_MAX_TASK_USDC": str(max_task_usdc),
    }
    key = os.environ.get(private_key_env)
    if allow_writes and key:
        env[private_key_env] = key
    if extra_env:
        env.update(extra_env)
    return StdioServerParameters(command="npx", args=["-y", "sic-escrow-mcp"], env=env)


def sic_tools(**kwargs: Any):
    """Return a smolagents ToolCollection wired to SIC over MCP stdio."""
    from smolagents import ToolCollection

    return ToolCollection.from_mcp(sic_server_params(**kwargs), trust_remote_code=True)
