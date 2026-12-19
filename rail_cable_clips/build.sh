#!/bin/zsh
# Writes stl/, step/ and png/. Needs uv (https://docs.astral.sh/uv/); it fetches cadquery by itself. Run from this folder.
set -e
uv run --python 3.11 --with cadquery==2.8.0 --with trimesh python rail_cable_clips.py
uv run --python 3.11 --with cadquery==2.8.0 --with trimesh --with pyvista python render.py
