import pytest


def _preflight(client, origin):
    return client.options(
        "/api/track/view",
        headers={
            "Origin": origin,
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "content-type",
        },
    )


@pytest.mark.parametrize(
    "origin",
    [
        "https://nap-impacta.vercel.app",
        "https://nap-impacta-napimpacta.vercel.app",
        "https://nap-impacta-p9lvwhzn8-napimpacta.vercel.app",
        "https://nap-impacta-git-main-napimpacta.vercel.app",
    ],
)
def test_cors_allows_project_origins(client, origin):
    r = _preflight(client, origin)
    assert r.status_code == 200
    assert r.headers["access-control-allow-origin"] == origin


@pytest.mark.parametrize(
    "origin",
    [
        "https://nap-impacta-evil.vercel.app",
        "https://evil-nap-impacta.vercel.app",
        "https://nap-impacta.vercel.app.evil.com",
        "https://nap-impacta-x-napimpacta.vercel.app.evil.com",
    ],
)
def test_cors_rejects_foreign_origins(client, origin):
    r = _preflight(client, origin)
    assert "access-control-allow-origin" not in r.headers
