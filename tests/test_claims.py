"""Jede Zahl der README wird hier nachgerechnet, mit denselben Funktionen wie in der App."""

from pathlib import Path

import pytest

import ldu_algorithm as A
import ldu_evaluation as ev

README = (Path(__file__).resolve().parent.parent / "README.md").read_text(encoding="utf-8")


def test_beispiel_a_gut_b_schwach():
    t = A.gleichgewicht(1.0, 2.0)
    assert ev.zahl(t, 3) == "0,618" and ev.prozent(float(A.sicherer_anteil(t, 1.0, 2.0))) == "61,8 %"
    assert "t\\* = 0,618, A bekommt 61,8 %" in README


def test_kosten_um_ein_zehntel():
    frueh, spaet = A.abweichung(0.1, 1.0, 2.0)
    assert ev.punkte(frueh) == "10,0" and ev.punkte(spaet) == "13,4"
    assert "zu früh um **10,0 Punkte** und zu\n  spät um **13,4 Punkte**" in README


def test_gleich_gut():
    t = A.gleichgewicht(1.0, 1.0)
    assert ev.zahl(t, 3) == "0,500" and float(A.sicherer_anteil(t, 1.0, 1.0)) == pytest.approx(0.5)
    frueh, spaet = A.abweichung(0.1, 1.0, 1.0)
    assert ev.punkte(frueh) == ev.punkte(spaet) == "10,0"
    assert "t\\* = 0,500, beide 50 %" in README


def test_erklaerung_der_gleichung_gilt_fuer_alle_paare():
    for z in ev.tabelle_paare():
        assert z["t"] ** z["pa"] + z["t"] ** z["pb"] == pytest.approx(1, abs=1e-9)
        assert z["anteil"] == pytest.approx(z["t"] ** z["pa"], abs=1e-9)
