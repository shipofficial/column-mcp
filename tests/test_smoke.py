import json, importlib.resources as r

def test_manifest_loads():
    m = json.loads(r.files("column_mcp").joinpath("tools.json").read_text())
    assert m["tools"] and all("annotations" in t for t in m["tools"])
