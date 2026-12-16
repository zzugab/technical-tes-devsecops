import json
import os
import urllib.request
import urllib.error

BASE = os.environ.get("CRUD_URL", "http://127.0.0.1:8003")

def request(method, path, body=None, expected=200):
    req = urllib.request.Request(BASE + path,
        data=None if body is None else json.dumps(body).encode(),
        headers={"Content-Type": "application/json"}, method=method)
    try:
        response = urllib.request.urlopen(req, timeout=10)
    except urllib.error.HTTPError as exc:
        response = exc
    with response:
        if response.code != expected:
            raise RuntimeError((method, path, response.code, expected))
        print(f"PASS {method} {path}: HTTP {response.code}")
        return json.loads(response.read())

request("GET", "/health")
created = request("POST", "/notes/", {"title":"Demo note", "description":"CRUD smoke test"}, 201)
note_id = created["id"]
path = f"/notes/{note_id}/"
assert request("GET", path)["title"] == "Demo note"
assert any(note["id"] == note_id for note in request("GET", "/notes/"))
assert request("PUT", path, {"title":"Updated note", "description":"Updated description"})["title"] == "Updated note"
request("DELETE", path)
request("GET", path, expected=404)
print("All CRUD checks passed.")
