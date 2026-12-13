from app.main import app

def test_health():
    assert app.test_client().get("/health").json["status"] == "ok"

def test_rejects_bad_image():
    r = app.test_client().post("/scan", json={"image": "--help; rm -rf /"})
    assert r.status_code == 400