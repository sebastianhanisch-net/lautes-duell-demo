"""Das hörbare Duell mit je einem Versuch.

A legt zum Zeitpunkt x vor und überzeugt mit der Chance A(x) = x^pa, B zum Zeitpunkt y mit B(y) = y^pb. Scheitert ein Versuch, erfährt es die
andere Seite und wartet bis zum Stichtag t = 1, wo ihr Konzept sicher überzeugt. Ausgezahlt wird +1 (A bekommt alle Aufträge), -1 (B bekommt
alle) oder 0 (bleibt halbe-halbe)."""

import numpy as np


def quote(t, p):
    return np.asarray(t, dtype=float) ** p


def auszahlung(x, y, pa, pb):
    """Auszahlung an A (x, y als Zahlen oder Felder)."""
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    a, b = quote(x, pa), quote(y, pb)
    return np.where(x < y, 2 * a - 1, np.where(x > y, 1 - 2 * b, a - b))


def anteil(wert):
    """Erwarteter Anteil an den Aufträgen aus dem Wert zwischen -1 und +1."""
    return (1 + wert) / 2


def gleichgewicht(pa, pb):
    """Der Zeitpunkt t mit A(t) + B(t) = 1 (Bisektion)."""
    lo, hi = 0.0, 1.0
    for _ in range(80):
        mitte = (lo + hi) / 2
        if mitte**pa + mitte**pb > 1:
            hi = mitte
        else:
            lo = mitte
    return (lo + hi) / 2


def sicherer_anteil(x, pa, pb):
    """Anteil, den A mit dem Zeitpunkt x mindestens erwarten kann, egal wann B vorlegt: min(A(x), 1 - B(x))."""
    x = np.asarray(x, dtype=float)
    return np.minimum(quote(x, pa), 1 - quote(x, pb))


def abweichung(delta, pa, pb):
    """Verlorener sicherer Anteil, wenn A um delta zu früh bzw. zu spät vorlegt (beide als Anteil zwischen 0 und 1)."""
    t = gleichgewicht(pa, pb)
    basis = float(sicherer_anteil(t, pa, pb))
    frueh = basis - float(sicherer_anteil(max(t - delta, 0.0), pa, pb))
    spaet = basis - float(sicherer_anteil(min(t + delta, 1.0), pa, pb))
    return frueh, spaet
