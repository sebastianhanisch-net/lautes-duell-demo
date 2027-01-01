"""Wann legt man vor? - interaktive Konzept-Demo (Reihe „Zeitpunktspiele“, Stück 1)
Sebastian Hanisch - Operations Research und Machine Learning

Zwei Speditionen dürfen je einmal ein Konzept vorlegen, um alle Aufträge eines Verladers zu übernehmen; je später, desto besser ist es. Scheitert
ein Versuch, erfährt es die andere. Wann legt man vor?

Lauffähig mit: streamlit run app.py
"""

# ruff: noqa: E402  (die Hilfsimporte stehen absichtlich hinter dem ersten Aufruf von modul_frisch)
import modul_frisch

modul_frisch.aktualisieren(__file__)      # vor den Hilfsimporten: nach einem Update neu laden, bevor einzelne Namen importiert werden

import streamlit as st

import ldu_constants as C
from ldu_evaluation import (
    Settings,
    analyse,
    prozent,
    punkte,
    tabelle_abweichung,
    tabelle_paare,
    verdict_paare,
    verdict_richtung,
    verdict_zeitpunkt,
    zahl,
)
from ldu_layout import dunkles_design, kopf_css
from ldu_presets import bounds, init_session_state_defaults, load_permalink_settings, sidebar_presets, sync_query_params
from ldu_visualization import bild_anteil

modul_frisch.aktualisieren(__file__)      # zweiter Aufruf: Stand der eben erst geladenen Hilfsmodule merken

st.set_page_config(page_title="Wann legt man vor? – Sebastian Hanisch", layout="wide")

# Fester Kopf: nur der Titel bleibt beim Scrollen oben (Stylesheet in ldu_layout.py).
st.html(kopf_css(dunkles_design()))
with st.container(key="kopf"):
    st.title("📣 Wann legt man vor?")
st.markdown(
    """
Ein Verlader gibt seine Aufträge heute **je zur Hälfte** an zwei Speditionen. Bis zum **Stichtag** darf jede **einmal** ein Konzept vorlegen, um
alles zu übernehmen. Je später, desto reifer das Konzept, aber die andere wartet nicht. Wann legt man vor?

Weiter unten: **🔬 Zu früh oder zu spät?**, **🔬 Wer besser ist, wartet nicht anders**, **🚧 Wo die Annahmen enden** und der Expander
**📐 Mathematische Formulierung**.
"""
)

with st.expander("So funktioniert das Vorlegen", expanded=True):
    st.markdown(
        """
1. Die Zeit läuft von **0 (heute)** bis **1 (Stichtag)**. Wer zum Zeitpunkt t vorlegt, **überzeugt mit der Chance A(t)** bzw. B(t). Am
   Stichtag überzeugt jedes Konzept sicher.
2. Wer überzeugt, bekommt alle Aufträge **sofort und endgültig**. Wer scheitert, hat seinen Versuch verbraucht, und **die andere erfährt es**.
   Hat sie ihren Versuch noch, wartet sie bis zum Stichtag und gewinnt sicher.
3. Legen beide gleichzeitig vor, zählt, wer überzeugt; überzeugen beide oder keine, bleibt es bei halbe-halbe. Ob ein Konzept überzeugt, hängt
   nicht vom anderen ab.
4. Gezeigt wird der **Anteil an den Aufträgen**, den A erwarten kann. Der **sichere Anteil** ist der, den A mindestens erwarten kann, egal wann
   B vorlegt.
        """
    )

st.caption("🔗 Die Adresszeile oben spiegelt Ihre aktuelle Konfiguration wider – einfach kopieren, um ein Szenario zu teilen.")

load_permalink_settings()
init_session_state_defaults()

with st.sidebar:
    sidebar_presets()  # Schnellstart oben, das aktive Preset ist hervorgehoben
    st.header("⚙️ Einstellungen")
    pa = st.selectbox(
        "Wie gut überzeugt A?", C.P_WERTE, format_func=C.KURVEN_NAMEN.get, key="pa_select",
        help="Die Chance von A, mit dem Konzept zum Zeitpunkt t zu überzeugen.",
    )
    pb = st.selectbox(
        "Wie gut überzeugt B?", C.P_WERTE, format_func=C.KURVEN_NAMEN.get, key="pb_select",
        help="Die Chance von B, mit dem Konzept zum Zeitpunkt t zu überzeugen.",
    )

a = analyse(Settings(float(pa), float(pb), float(st.session_state["x_slider"])))

# --- Ergebnis ------------------------------------------------------------------------------------------------------------------------------

st.markdown("## 🎯 Der beste Zeitpunkt")
m1, m2, m3 = st.columns(3)
m1.metric("Beide legen vor bei", f"t = {zahl(a.t_stern, 3)}")
m2.metric("Anteil von A", prozent(a.anteil_stern))
m3.metric("Chance von A / B dort", f"{prozent(a.chance_a, 0)} / {prozent(a.chance_b, 0)}")
st.caption("Bei diesem Zeitpunkt gilt A(t) + B(t) = 1: Die Chance, selbst zu überzeugen, ist so groß wie die Chance, dass die andere scheitert.")

st.markdown("### Und wenn A zu einem anderen Zeitpunkt vorlegt?")
st.slider("A legt vor bei t =", *bounds("x_slider"), step=C.X_SCHRITT, key="x_slider")
st.plotly_chart(bild_anteil(a.settings.pa, a.settings.pb, a.settings.x, a.t_stern), width="stretch", key="anteil_chart")
st.caption(
    "Dicke Linie: sicherer Anteil von A. Früh begrenzt ihn die eigene Chance A(t), spät die Gefahr, dass B kurz vorher mit der Chance B(t) "
    "gewinnt. B wird hier als Gegenspieler angenommen, der den Zeitpunkt von A kennt und am ungünstigsten antwortet. Legt B dagegen einfach "
    "beim besten Zeitpunkt vor, kostet A ein zu spätes Vorlegen nichts."
)
kind, text = verdict_zeitpunkt(a)
getattr(st, kind)(text)

sync_query_params({"pa_select": float(pa), "pb_select": float(pb), "x_slider": a.settings.x})

st.markdown("---")

# --- Experimente ---------------------------------------------------------------------------------------------------------------------------

st.subheader("🔬 Zu früh oder zu spät?")
st.caption("Verlorener sicherer Anteil in Prozentpunkten, wenn A den besten Zeitpunkt um diesen Abstand verfehlt.")
zeilen = tabelle_abweichung(a.settings.pa, a.settings.pb)
st.dataframe(
    [{"Abstand": zahl(z["delta"]), "zu früh": punkte(z["frueh"]), "zu spät": punkte(z["spaet"])} for z in zeilen],
    hide_index=True, width="stretch",
)
kind, text = verdict_richtung(zeilen)
getattr(st, kind)(text)

st.markdown("---")

st.subheader("🔬 Wer besser ist, wartet nicht anders")
st.caption("Bester Zeitpunkt (links) und Anteil von A (rechts) für alle Kurvenpaare. Zeilen: Kurve von A; Spalten: Kurve von B.")
paare = tabelle_paare()
links, rechts = st.columns(2)
for spalte, schluessel, titel, fmt in ((links, "t", "Bester Zeitpunkt t", lambda v: zahl(v, 3)), (rechts, "anteil", "Anteil von A", prozent)):
    spalte.markdown(f"**{titel}**")
    spalte.dataframe(
        [
            {"A \\ B": C.KURVEN_NAMEN[qa], **{C.KURVEN_NAMEN[z["pb"]]: fmt(z[schluessel]) for z in paare if z["pa"] == qa}}
            for qa in C.P_WERTE
        ],
        hide_index=True, width="stretch",
    )
kind, text = verdict_paare(a, paare)
getattr(st, kind)(text)

st.markdown("---")

# --- Grenzen -------------------------------------------------------------------------------------------------------------------------------

st.subheader("🚧 Wo die Annahmen enden")
st.markdown(
    """
| Annahme | Was sich ändert, wenn sie nicht gilt | Wo es weitergeht |
|---|---|---|
| **Jede Seite hat einen Versuch.** | Wer mehrmals vorlegen darf, fängt früher an, und die Anzahl der Versuche zählt mit der Qualität. | Stück 2 der Reihe |
| **Ein Fehlschlag wird bekannt.** | Merkt die andere nichts, gibt es keinen festen besten Zeitpunkt mehr. | Stück 3 der Reihe |
| **Beide kennen beide Kurven.** | Wer die Kurve der anderen nur schätzt, trifft den Zeitpunkt nicht sicher. | hier nicht behandelt |
| **Warten kostet nichts.** | Kosten der Vorbereitung können die Entscheidung verschieben. | hier nicht behandelt |
| **Der eine gewinnt, was der andere verliert.** | Könnte der Verlader auch ganz abspringen, wäre es kein Nullsummenspiel mehr. | hier nicht behandelt |
"""
)

st.markdown("---")

with st.expander("📐 Mathematische Formulierung"):
    st.markdown(
        r"""
**Modell.** $A, B$ sind die Chancen zu überzeugen, stetig und wachsend mit $A(0)=B(0)=0$, $A(1)=B(1)=1$; hier $A(t)=t^{p}$,
$B(t)=t^{q}$. A legt bei $x$ vor, B bei $y$, beide kennen beide Kurven. A erhält

$$M(x,y)=\begin{cases}2A(x)-1 & x<y\\ A(x)-B(x) & x=y\\ 1-2B(y) & x>y\end{cases}$$

($+1$: alle Aufträge an A, $-1$: alle an B; der Anteil von A ist $\tfrac12(1+M)$.)

**Satz.** Ist $t^\ast$ die Lösung von $A(t)+B(t)=1$, dann ist $(t^\ast,t^\ast)$ ein Sattelpunkt: Der Spielwert ist $V=2A(t^\ast)-1=1-2B(t^\ast)$,
und der Anteil von A ist $A(t^\ast)$.

**Beweis.** Gegen $y=t^\ast$ bekommt A mit $x<t^\ast$ nur $2A(x)-1<V$, mit $x=t^\ast$ genau $A(t^\ast)-B(t^\ast)=V$ und mit $x>t^\ast$ genau
$1-2B(t^\ast)=V$: Mehr als $V$ ist nicht zu holen. Spiegelbildlich kann B die Auszahlung an A gegen $x=t^\ast$ nicht unter $V$ drücken. Dafür
genügt, dass $A$ und $B$ wachsen.

**Sicherer Anteil.** Wählt A den Zeitpunkt $x$ und B den für A ungünstigsten, so bleibt A der Anteil $\min\{A(x),\,1-B(x)\}$: Kommt B später,
zählt nur die eigene Chance; kommt B früher, ist der ungünstigste Zeitpunkt unmittelbar vor $x$. Am größten ist dieser Anteil bei $t^\ast$.

**Literatur.**
* Y. Teraoka: 決闘のゲーム理論 (Spieltheorie des Duells), *RIMS Kokyuroku* 1802 (2012), S. 172–178 (japanisch); Satz 1, dort
  unter etwas stärkeren Voraussetzungen an $A$ und $B$.
        """
    )

st.markdown("---")
st.caption(
    "Diese Demo ist Teil des Portfolios von [Sebastian Hanisch](https://sebastianhanisch.net) – "
    "Operations Research und Machine Learning ([Über mich](https://sebastianhanisch.net/ueber-mich.html)). "
    "Mehr zu den Demos: [Interaktive Demos](https://sebastianhanisch.net/demos.html)."
)
