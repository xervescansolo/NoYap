import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "scripts"))
from noyap import lint, tokens

assert lint("Done: build green. Test: installed.")["verdict"] == "OK"
assert lint("Great question! Let me help, hope this helps, basically actually sorry.")["verdict"] == "CUT"
assert tokens("hello world") >= 2
print("all tests pass")
