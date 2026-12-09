#!/usr/bin/env python3
"""Rank melee weapons by damage per stamina. Usage: python3 rank.py"""
import json, pathlib
data = json.loads((pathlib.Path(__file__).parent / "weapons.json").read_text())
rows = [(n, s["damage_per_stamina"]) for n, s in data["melee_stats"].items() if "damage_per_stamina" in s]
for name, dps in sorted(rows, key=lambda r: -r[1]):
    print(f"{name:<16} {dps:.2f} damage per stamina")
