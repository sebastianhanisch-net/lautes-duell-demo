"""Ränder: Start, Stichtag, alle Kurvenpaare, Vertauschen der Seiten."""

import numpy as np
import pytest

import ldu_algorithm as A
import ldu_constants as C

PAARE = [(a, b) for a in C.P_WERTE for b in C.P_WERTE]


def test_am_start_und_am_stichtag_ist_nichts_sicher():
    for pa, pb in PAARE:
        assert float(A.sicherer_anteil(0.0, pa, pb)) == 0.0   # Chance null
        assert float(A.sicherer_anteil(1.0, pa, pb)) == 0.0   # B hat kurz vorher vorgelegt


@pytest.mark.parametrize("pa,pb", PAARE)
def test_bester_zeitpunkt_ist_innen_und_loest_die_gleichung(pa, pb):
    t = A.gleichgewicht(pa, pb)
    assert 0 < t < 1
    assert t**pa + t**pb == pytest.approx(1, abs=1e-9)
    assert A.gleichgewicht(pb, pa) == pytest.approx(t, abs=1e-12)


@pytest.mark.parametrize("pa,pb", PAARE)
def test_anteile_der_beiden_seiten_ergaenzen_sich(pa, pb):
    t = A.gleichgewicht(pa, pb)
    assert float(A.sicherer_anteil(t, pa, pb)) + float(A.sicherer_anteil(t, pb, pa)) == pytest.approx(1, abs=1e-9)


def test_sicherer_anteil_nimmt_felder_an():
    t = np.linspace(0, 1, 11)
    assert A.sicherer_anteil(t, 1.0, 1.0).shape == t.shape


def test_grosse_abweichung_wird_an_den_raendern_begrenzt():
    frueh, spaet = A.abweichung(5.0, 1.0, 1.0)
    assert frueh == pytest.approx(0.5) and spaet == pytest.approx(0.5)
