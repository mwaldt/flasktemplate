import json
import pytest


def test_health_ok(client):
    resp = client.get("/health/ok")
    assert resp.status_code == 200
    js = json.loads(resp.data)
    assert js == {'status': 'ok'}


def test_request_boom(client):
    with pytest.raises(Exception):
        response = client.get("/health/boom")
