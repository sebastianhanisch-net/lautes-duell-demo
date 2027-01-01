"""Kennzahlen, Tabellen und Verdikte."""

from dataclasses import dataclass

import ldu_algorithm as A
import ldu_constants as C


def zahl(x, stellen=2):
    return f"{x:.{stellen}f}".replace(".", ",")


def prozent(anteil, stellen=1):
    return f"{zahl(100 * anteil, stellen)} %"


def punkte(differenz, stellen=1):
    return zahl(100 * differenz, stellen)


@dataclass(frozen=True)
class Settings:
    pa: float = C.DEFAULT_PA
    pb: float = C.DEFAULT_PB
    x: float = C.DEFAULT_X


@dataclass(frozen=True)
class Analysis:
    settings: Settings
    t_stern: float
    anteil_stern: float       # Anteil von A, wenn beide bei t* vorlegen
    chance_a: float           # Chance von A, bei t* zu überzeugen
    chance_b: float
    sicher_x: float           # sicherer Anteil von A beim gewählten Zeitpunkt


def analyse(s):
    t = A.gleichgewicht(s.pa, s.pb)
    return Analysis(
        s, t, float(A.sicherer_anteil(t, s.pa, s.pb)), float(A.quote(t, s.pa)), float(A.quote(t, s.pb)),
        float(A.sicherer_anteil(s.x, s.pa, s.pb)),
    )


def verdict_zeitpunkt(a):
    x, t = a.settings.x, a.t_stern
    if abs(x - t) <= C.TOLERANZ + 1e-9:
        return "success", (
            f"**Bester Zeitpunkt {'getroffen' if abs(x - t) < 5e-4 else 'nahezu getroffen'}** (t = {zahl(x)}, genau {zahl(t, 3)}): A kann "
            f"mindestens {prozent(a.sicher_x)} der Aufträge erwarten, egal wann B vorlegt."
        )
    verlust = a.anteil_stern - a.sicher_x
    richtung = "Zu früh" if x < t else "Zu spät"
    grund = (
        "So früh scheitert der Versuch öfter, und danach wartet B bis zum Stichtag." if x < t
        else "B kann kurz vorher vorlegen und hat dann mit der Chance B(t) alles."
    )
    return "warning", (
        f"**{richtung}:** Bei t = {zahl(x)} kann A im ungünstigsten Fall nur {prozent(a.sicher_x)} erwarten, {punkte(verlust)} Punkte "
        f"weniger als beim besten Zeitpunkt t = {zahl(t, 3)}. {grund}"
    )


def tabelle_abweichung(pa, pb):
    zeilen = []
    for delta in C.ABWEICHUNGEN:
        frueh, spaet = A.abweichung(delta, pa, pb)
        zeilen.append({"delta": delta, "frueh": frueh, "spaet": spaet})
    return zeilen


def verdict_richtung(zeilen):
    z = next(z for z in zeilen if abs(z["delta"] - 0.1) < 1e-12)
    diff = z["spaet"] - z["frueh"]
    if abs(diff) < 5e-4:
        return "info", (
            f"Um 0,1 daneben kostet in beide Richtungen gleich viel: {punkte(z['frueh'])} Punkte. Beide Kurven sind hier Geraden mit gleicher Steigung."
        )
    teurer, billiger = ("Zu spät", "zu früh") if diff > 0 else ("Zu früh", "zu spät")
    hoch, tief = (z["spaet"], z["frueh"]) if diff > 0 else (z["frueh"], z["spaet"])
    return "info", (
        f"**Bei einem Abstand von 0,1 ist {teurer.lower()} teurer als {billiger}:** {punkte(hoch)} statt {punkte(tief)} Punkte. Zu früh zählt "
        f"die Kurve von A, zu spät die von B."
    )


def tabelle_paare():
    """Bester Zeitpunkt und Anteil von A für alle Kurvenpaare."""
    zeilen = []
    for pa in C.P_WERTE:
        for pb in C.P_WERTE:
            t = A.gleichgewicht(pa, pb)
            zeilen.append({"pa": pa, "pb": pb, "t": t, "anteil": float(A.sicherer_anteil(t, pa, pb))})
    return zeilen


def verdict_paare(a, zeilen):
    s = a.settings
    t_tausch = next(z["t"] for z in zeilen if z["pa"] == s.pb and z["pb"] == s.pa)
    if s.pa == s.pb:
        return "info", (
            f"Beide sind gleich gut: jede Seite hat beim besten Zeitpunkt t = {zahl(a.t_stern, 3)} genau die Hälfte. Im Raster ist der "
            f"Zeitpunkt für ein Paar und sein vertauschtes Paar derselbe."
        )
    besser = "A" if s.pa < s.pb else "B"
    return "info", (
        f"{besser} ist besser, und trotzdem ist der beste Zeitpunkt **für beide t = {zahl(a.t_stern, 3)}** (vertauscht man die Kurven: "
        f"{zahl(t_tausch, 3)}). Besser zu sein gibt keiner Seite einen eigenen Zeitpunkt, sondern einen anderen Anteil: "
        f"A hat {prozent(a.anteil_stern)}."
    )
