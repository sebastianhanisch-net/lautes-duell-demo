"""Unabhängiger Rechenweg: das Duell als Matrixspiel auf einem Zeitraster (LP) und der sichere Anteil durch Durchprobieren aller Gegenzeiten.

Auszahlung hier eigens als Doppelschleife hingeschrieben, nicht aus ldu_algorithm übernommen."""

import numpy as np
import pytest
from scipy.optimize import linprog

import ldu_algorithm as A
import ldu_constants as C

PAARE = [(a, b) for a in C.P_WERTE for b in C.P_WERTE]
N = 200


def _matrix(pa, pb):
    m = np.empty((N, N))
    for i in range(N):
        x = (i + 1) / N
        a = x**pa
        for j in range(N):
            y = (j + 1) / N
            b = y**pb
            if i < j:
                m[i, j] = a * 1 + (1 - a) * -1
            elif i > j:
                m[i, j] = b * -1 + (1 - b) * 1
            else:
                m[i, j] = a * (1 - b) - b * (1 - a)
    return m


def _wert(m):
    z, s = m.shape
    c = np.zeros(z + 1)
    c[-1] = -1
    a_ub = np.hstack([-m.T, np.ones((s, 1))])
    a_eq = np.ones((1, z + 1))
    a_eq[0, -1] = 0
    r = linprog(c, A_ub=a_ub, b_ub=np.zeros(s), A_eq=a_eq, b_eq=[1], bounds=[(0, None)] * z + [(None, None)], method="highs")
    assert r.status == 0
    return r.x[-1]


@pytest.mark.parametrize("pa,pb", PAARE)
def test_rasterspiel_hat_den_wert_der_formel(pa, pb):
    t = A.gleichgewicht(pa, pb)
    formel = 2 * t**pa - 1
    assert _wert(_matrix(pa, pb)) == pytest.approx(formel, abs=6 * max(pa, pb) / N)


@pytest.mark.parametrize("pa,pb", PAARE)
def test_sicherer_anteil_gegen_alle_gegenzeiten(pa, pb):
    y = np.linspace(0, 1, 20001)[1:]
    for x in (0.1, 0.35, 0.5, 0.618, 0.8, 0.97):
        a, b = x**pa, y**pb
        auszahlung = np.where(x < y, 2 * a - 1, np.where(x > y, 1 - 2 * b, a - b))
        # unmittelbar vor x geht B am nächsten heran
        auszahlung = np.append(auszahlung, 1 - 2 * (x - 1e-9) ** pb)
        assert (1 + auszahlung.min()) / 2 == pytest.approx(float(A.sicherer_anteil(x, pa, pb)), abs=1e-6)


@pytest.mark.parametrize("pa,pb", [(1.0, 2.0), (2.0, 1.0), (1.0, 1.0), (0.5, 3.0)])
def test_kein_zeitpunkt_sichert_mehr_als_der_beste(pa, pb):
    t = np.linspace(0, 1, 100001)
    bester = float(A.sicherer_anteil(A.gleichgewicht(pa, pb), pa, pb))
    assert float(A.sicherer_anteil(t, pa, pb).max()) <= bester + 1e-9
