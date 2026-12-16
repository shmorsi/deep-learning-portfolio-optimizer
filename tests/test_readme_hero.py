"""The first screen of README.md is generated from the committed results.

Numbers are formatted by scripts/write_readme.py, so a hand-edited figure fails here.
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _writer():
    spec = importlib.util.spec_from_file_location("write_readme", ROOT / "scripts" / "write_readme.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_first_screen_matches_the_committed_wealth_and_pension_results():
    writer = _writer()
    site = json.loads((ROOT / "reports" / "site_wealth.json").read_text())
    pension = json.loads((ROOT / "reports" / "pension" / "summary.json").read_text())
    readme = (ROOT / "README.md").read_text()
    hero, rest = readme.split("## What is in this repository", 1)
    performance, comparisons = site["performance"], site["comparisons"]
    deep, market = performance["deep"], performance["market"]
    primary = comparisons["deep - market"]

    assert writer.money(deep["terminal_wealth"]) in hero
    assert writer.money(market["terminal_wealth"]) in hero
    assert writer.money(performance["risk_parity"]["terminal_wealth"]) in hero
    assert writer.money(performance["momentum_tilt"]["terminal_wealth"]) in hero
    assert writer.num(primary["t_nw"]) in hero
    assert writer.pct(primary["diff_log_growth"], sign=True) in hero
    assert primary["verdict"] in hero
    assert "not statistically significant" in hero
    assert "Market question." in hero
    assert "Why it matters." in hero
    assert "Skills shown." in hero
    assert "reports/figures/wealth/growth.png" in hero
    assert "python -m dpc.cli quickstart" in hero
    assert "actions/workflows/ci.yml/badge.svg" in hero

    def cost(x: float) -> str:
        return f"${100 * x:.1f}"

    simulated, history = pension["simulated"], pension["history"]
    learned, glide = simulated["policies"]["Learned policy"], simulated["policies"]["Glide path"]
    learned_h, glide_h = history["policies"]["Learned policy"], history["policies"]["Glide path"]
    assert cost(learned["mean_cost"]) in hero and cost(glide["mean_cost"]) in hero
    assert cost(learned_h["mean_cost"]) in hero and cost(glide_h["mean_cost"]) in hero
    assert history["learned_minus"]["Glide path"]["verdict"] in hero
    assert f"{history['starts']} real 20-year" in hero
    assert f"{simulated['scenarios']:,} simulated futures" in hero

    # The detailed study is still below the first screen, with the same primary verdict.
    assert "## Summary" in rest
    assert writer.money(deep["terminal_wealth"]) in rest
    assert "<!-- pension:start -->" in rest and "<!-- risk:start -->" in rest
    assert "<!-- institutional:start -->" in rest and "<!-- derivatives:end -->" in rest
