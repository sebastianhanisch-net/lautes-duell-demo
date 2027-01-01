"""Verdikte an gesetzten Werten: jede Art und jede Zahl im Text."""

import math

import ldu_evaluation as ev

GOLD = (math.sqrt(5) - 1) / 2


def _analyse(x, pa=1.0, pb=2.0):
    return ev.analyse(ev.Settings(pa, pb, x))


def test_zahlen_mit_komma():
    assert ev.zahl(0.618, 3) == "0,618"
    assert ev.prozent(0.518) == "51,8 %"
    assert ev.punkte(0.1336) == "13,4"


def test_zu_frueh_nennt_verlust_und_besten_zeitpunkt():
    kind, text = ev.verdict_zeitpunkt(_analyse(0.52))
    assert kind == "warning" and "**Zu früh:**" in text
    assert "nur 52,0 % erwarten" in text and "9,8 Punkte weniger" in text and "t = 0,618" in text


def test_zu_spaet():
    kind, text = ev.verdict_zeitpunkt(_analyse(0.72))
    assert kind == "warning" and "**Zu spät:**" in text and "48,2 %" in text


def test_innerhalb_der_toleranz_gilt_als_getroffen():
    assert ev.verdict_zeitpunkt(_analyse(0.62))[0] == "success"
    assert ev.verdict_zeitpunkt(_analyse(0.61))[0] == "warning"
    assert ev.verdict_zeitpunkt(_analyse(0.5, 1.0, 1.0))[0] == "success"


def test_richtung_zu_spaet_teurer():
    kind, text = ev.verdict_richtung(ev.tabelle_abweichung(1.0, 2.0))
    assert kind == "info" and "**Bei einem Abstand von 0,1 ist zu spät teurer als zu früh:**" in text
    assert "13,4 statt 10,0 Punkte" in text


def test_richtung_zu_frueh_teurer():
    kind, text = ev.verdict_richtung(ev.tabelle_abweichung(2.0, 1.0))
    assert "**Bei einem Abstand von 0,1 ist zu früh teurer als zu spät:**" in text


def test_richtung_gleich_teuer_bei_gleichen_geraden():
    kind, text = ev.verdict_richtung(ev.tabelle_abweichung(1.0, 1.0))
    assert "gleich viel: 10,0 Punkte" in text


def test_paare_text_bei_gleichen_und_ungleichen_kurven():
    paare = ev.tabelle_paare()
    gleich = ev.verdict_paare(_analyse(0.5, 1.0, 1.0), paare)[1]
    assert "genau die Hälfte" in gleich and "t = 0,500" in gleich
    ungleich = ev.verdict_paare(_analyse(0.5, 2.0, 1.0), paare)[1]
    assert ungleich.startswith("B ist besser") and "0,618" in ungleich and "38,2 %" in ungleich
    besser = ev.verdict_paare(_analyse(0.5, 1.0, 2.0), paare)[1]
    assert besser.startswith("A ist besser") and "61,8 %" in besser
