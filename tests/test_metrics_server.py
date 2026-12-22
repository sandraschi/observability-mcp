"""The metrics server must not listen on the network unless asked to (Windows Firewall prompt)."""

from unittest.mock import AsyncMock

import pytest

from observability_mcp import server


@pytest.mark.asyncio
@pytest.mark.parametrize(("env", "addr"), [(None, "127.0.0.1"), ("192.0.2.1", "192.0.2.1")])
async def test_metrics_server_bind_address(monkeypatch, env, addr):
    calls = []
    monkeypatch.setattr(server, "start_http_server", lambda *a, **k: calls.append((a, k)))
    monkeypatch.setattr(server.storage, "set", AsyncMock())
    monkeypatch.setattr(server.storage, "get", AsyncMock(return_value=None))
    monkeypatch.setenv("PROMETHEUS_PORT", "19091")
    monkeypatch.delenv("PROMETHEUS_HOST", raising=False)
    if env:
        monkeypatch.setenv("PROMETHEUS_HOST", env)

    async with server.server_lifespan(server.mcp):
        pass

    assert calls == [((19091,), {"addr": addr})]
