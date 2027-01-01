"""Beispiel von Hand: A überzeugt mit t, B mit t². Der beste Zeitpunkt löst t + t² = 1, also t = (√5 − 1)/2."""

import math

import numpy as np
import pytest

import ldu_algorithm as A

GOLD = (math.sqrt(5) - 1) / 2


def test_bester_zeitpunkt_im_handbeispiel():
    assert A.gleichgewicht(1.0, 2.0) == pytest.approx(GOLD, abs=1e-12)
    assert A.gleichgewicht(1.0, 1.0) == pytest.approx(0.5, abs=1e-12)


def test_anteil_beim_besten_zeitpunkt_ist_die_eigene_chance():
    assert float(A.sicherer_anteil(GOLD, 1.0, 2.0)) == pytest.approx(GOLD, abs=1e-9)


def test_zu_frueh_und_zu_spaet_im_handbeispiel():
    # 0,1 zu früh: sicher ist A(t) = 0,518; 0,1 zu spät: 1 − B(t) = 1 − 0,718² = 0,484
    frueh, spaet = A.abweichung(0.1, 1.0, 2.0)
    assert frueh == pytest.approx(0.1, abs=1e-9)
    assert spaet == pytest.approx(GOLD - (1 - (GOLD + 0.1) ** 2), abs=1e-9)
    assert spaet == pytest.approx(0.1336, abs=1e-4)


def test_auszahlung_in_den_drei_faellen():
    assert float(A.auszahlung(0.3, 0.6, 1.0, 2.0)) == pytest.approx(2 * 0.3 - 1)
    assert float(A.auszahlung(0.6, 0.3, 1.0, 2.0)) == pytest.approx(1 - 2 * 0.09)
    assert float(A.auszahlung(0.5, 0.5, 1.0, 2.0)) == pytest.approx(0.5 - 0.25)


def test_anteil_aus_dem_wert():
    assert A.anteil(-1) == 0 and A.anteil(0) == 0.5 and A.anteil(1) == 1
    assert np.allclose(A.anteil(np.array([-0.5, 0.5])), [0.25, 0.75])
