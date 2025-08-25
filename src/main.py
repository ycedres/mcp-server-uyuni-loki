#!/usr/bin/env python3

from typing import Any
import httpx
from mcp.server.fastmcp import FastMCP
from rpdb import set_trace as bk

mcp = FastMCP("uyuni-loki")

LOKI_URL = "http://localhost:3100/loki/api/v1/query_range"
HEADERS = {
    "User-Agent": "uyuni-loki/0.1",
    "Accept": "application/json"
}

async def _query_loki(component: str, start_time: str, end_time: str) -> dict[str, Any] | str:
    """A generic helper to query Loki for a given component's logs."""
    try:
        async with httpx.AsyncClient() as client:
            params = {
                'query': f'{{job="{component}"}}',
                'start': start_time,
                'end': end_time
            }
            response = await client.get(LOKI_URL, params=params, headers=HEADERS, timeout=30.0)
            response.raise_for_status()
            return response.json()
    except Exception:
        return f"Unable to fetch {component} logs"

@mcp.tool()
async def query_postgresql_logs(start_time:str, end_time:str) -> dict[str, Any] | str:
    """
    Fetches PostgreSQL logs to diagnose and troubleshoot database-related issues.
    
    Use this tool for root cause analysis of problems like connection errors, slow
    queries, or other unexpected database behavior.

    Args:
        start_time (str): The start of the investigation time range in ISO 8601 format (e.g., '2025-08-25T11:00:00Z').
        end_time (str): The end of the investigation time range in ISO 8601 format (e.g., '2025-08-25T11:30:00Z').
    """
    return await _query_loki("postgresql", start_time, end_time)

@mcp.tool()
async def query_apache_logs(start_time: str, end_time: str) -> dict[str, Any] | str:
    """
    Fetches Apache web server logs to find the root cause of web UI or API issues.

    This is essential for troubleshooting HTTP errors (e.g., 5xx, 4xx), performance
    degradation, or problems with user access to the Uyuni interface.

    Args:
        start_time (str): The start of the investigation time range in ISO 8601 format (e.g., '2025-08-25T11:00:00Z').
        end_time (str): The end of the investigation time range in ISO 8601 format (e.g., '2025-08-25T11:30:00Z').
    """
    return await _query_loki("apache", start_time, end_time)

@mcp.tool()
async def query_cobbler_logs(start_time: str, end_time: str) -> dict[str, Any] | str:
    """
    Fetches Cobbler logs to diagnose issues related to system provisioning.
    
    Use this tool to investigate problems with PXE booting, autoinstallation (kickstart),
    or system record management.

    Args:
        start_time (str): The start of the investigation time range in ISO 8601 format (e.g., '2025-08-25T11:00:00Z').
        end_time (str): The end of the investigation time range in ISO 8601 format (e.g., '2025-08-25T11:30:00Z').
    """
    return await _query_loki("cobbler", start_time, end_time)

@mcp.tool()
async def query_reposync_logs(start_time: str, end_time: str) -> dict[str, Any] | str:
    """
    Fetches repository synchronization (reposync) logs to troubleshoot content issues.
    
    This is the primary tool for investigating problems with channel synchronization,
    missing packages, or content lifecycle management (CLM) errors.

    Args:
        start_time (str): The start of the investigation time range in ISO 8601 format (e.g., '2025-08-25T11:00:00Z').
        end_time (str): The end of the investigation time range in ISO 8601 format (e.g., '2025-08-25T11:30:00Z').
    """
    return await _query_loki("reposync", start_time, end_time)

@mcp.tool()
async def query_rhn_logs(start_time: str, end_time: str) -> dict[str, Any] | str:
    """
    Fetches RHN (Taskomatic) logs to diagnose problems with the server's task engine.
    
    Use this tool to find the root cause of issues with scheduled actions, such as
    patch application, system scans, or daily maintenance tasks that fail to run.

    Args:
        start_time (str): The start of the investigation time range in ISO 8601 format (e.g., '2025-08-25T11:00:00Z').
        end_time (str): The end of the investigation time range in ISO 8601 format (e.g., '2025-08-25T11:30:00Z').
    """
    return await _query_loki("rhn", start_time, end_time)

@mcp.tool()
async def query_salt_logs(start_time: str, end_time: str) -> dict[str, Any] | str:
    """
    Fetches Salt Master logs to troubleshoot issues with minions or job execution.
    
    This is crucial for diagnosing problems with client connectivity, state application,
    remote command execution, or Salt event bus issues.

    Args:
        start_time (str): The start of the investigation time range in ISO 8601 format (e.g., '2025-08-25T11:00:00Z').
        end_time (str): The end of the investigation time range in ISO 8601 format (e.g., '2025-08-25T11:30:00Z').
    """
    return await _query_loki("salt", start_time, end_time)

def main():
    mcp.run(transport='stdio')

if __name__ == "__main__":
    main()