#!/bin/zsh
# Writes stl/ and step/. Needs uv (https://docs.astral.sh/uv/); it fetches cadquery by itself. Run from this folder.
set -e
uv run --python 3.11 --with cadquery==2.8.0 --with trimesh python loc_line_rail_clamp.py
