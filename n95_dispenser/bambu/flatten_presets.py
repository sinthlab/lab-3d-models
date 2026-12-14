"""Flattens Bambu Studio system presets (inherits + include chains) into full JSONs the CLI can load.
Writes bambu/presets/{machine,process,filament}.json for the H2D 0.4 / 0.20 Standard / PETG Basic, with the
process overrides this part wants. Run with python3 -I."""
import json, pathlib, sys

SYS = pathlib.Path.home() / "Library/Application Support/BambuStudio/system/BBL"
OUT = pathlib.Path(__file__).parent / "presets"
META = {"inherits", "include", "instantiation"}


def load(sub, name):
    d = json.loads((SYS / sub / f"{name}.json").read_text())
    out = load(sub, d["inherits"]) if d.get("inherits") else {}
    inc = d.get("include") or []
    if isinstance(inc, str):                       # stored as a python-style list string in some files
        inc = json.loads(inc.replace("'", '"'))
    for i in inc:
        out.update({k: v for k, v in load(sub, i).items() if k not in META | {"name"}})
    out.update({k: v for k, v in d.items() if k not in META})
    return out


picks = {"machine": "Bambu Lab H2D 0.4 nozzle",
         "process": "0.20mm Standard @BBL H2D",
         "filament": "Bambu PETG Basic @BBL H2D 0.4 nozzle"}
overrides = {"process": {"wall_loops": "5",              # 2.0 mm walls print solid
                         "sparse_infill_density": "15%",
                         "enable_support": "0",
                         "curr_bed_type": "Textured PEI Plate"}}   # the user's plate (BambuStudio.conf curr_bed_type 4)
OUT.mkdir(exist_ok=True)
for sub, name in picks.items():
    d = load(sub, name)
    d.update(overrides.get(sub, {}))
    d["from"] = "system" if sub not in overrides else "User"
    if sub in overrides:
        d["name"] = name + " - n95 dispenser"
        d["inherits"] = name
    (OUT / f"{sub}.json").write_text(json.dumps(d, indent=2))
    print(sub, d["name"], len(d), "keys")
