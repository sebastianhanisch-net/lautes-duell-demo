# Wann legt man vor? – Streamlit-Demo

**[→ Demo live ausprobieren](https://sebastianhanisch-lautes-duell-demo.streamlit.app/)**

Erstes Stück der Reihe „Zeitpunktspiele: der richtige Moment“. Ein Verlader gibt seine Aufträge heute je zur Hälfte an zwei Speditionen. Bis zum Stichtag darf jede **einmal** ein Konzept vorlegen, um alles zu übernehmen. Je später, desto reifer das Konzept. Scheitert ein Versuch, erfährt es die andere und wartet bis zum Stichtag. **Wann legt man vor?**

## Warum dieses Problem

Man könnte vermuten, dass die bessere Spedition zu einem anderen Zeitpunkt vorlegt als die schwächere. Das stimmt hier nicht: Wenn beide sich bestmöglich absichern, legen sie zum selben Zeitpunkt vor. Gegen den ungünstigsten Gegenspieler kann Danebenliegen dagegen in beide Richtungen verschieden viel kosten: Zu früh zählt die eigene Kurve, zu spät die der anderen. Dass der Zeitpunkt für beide derselbe ist, ist bekannt (Teraoka, Satz 1). Die Demo macht es anschaulich.

## Modell

* Zeit t von 0 (heute) bis 1 (Stichtag). Wer zum Zeitpunkt t vorlegt, überzeugt mit der Chance A(t) = t^p bzw. B(t) = t^q. Am Stichtag überzeugt jedes Konzept sicher.
* Wählbare Kurven: p = 0,5 „sehr gut“, 1 „gut“, 1,5 „mäßig“, 2 „schwach“, 3 „sehr schwach“. Je größer p, desto kleiner die Chance vor dem Stichtag.
* Ein Versuch je Seite. Ein Fehlschlag wird sofort bekannt; hat die andere ihren Versuch noch, wartet sie bis zum Stichtag. Beide kennen beide Kurven.
* Wer überzeugt, bekommt alle Aufträge sofort und endgültig. Überzeugen bei gleichzeitigem Vorlegen beide oder keine, bleibt es bei halbe-halbe. Ob ein Konzept überzeugt, hängt nicht vom anderen ab.
* **Anteil** = erwarteter Anteil an den Aufträgen. **Sicherer Anteil** = der, den A mindestens erwarten kann, egal wann B vorlegt: min{A(t), 1 − B(t)}.

## Befunde

* Bester Zeitpunkt t\* mit A(t\*) + B(t\*) = 1; der Anteil von A ist A(t\*). Beide Seiten legen bei t\* vor (Teraoka, Satz 1).
* A gut (t), B schwach (t²): t\* = 0,618, A bekommt 61,8 %.
* Um 0,1 danebenliegen senkt den sicheren Anteil von A (B antwortet auf den Zeitpunkt am ungünstigsten) zu früh um **10,0 Punkte** und zu
  spät um **13,4 Punkte**.
* Gleich gut (t, t): t\* = 0,500, beide 50 %; um 0,1 daneben kostet in beide Richtungen 10,0 Punkte.

## Ehrliche Grenzen

* Ein Versuch je Seite, ein Fehlschlag wird bekannt, beide kennen beide Kurven, Warten kostet nichts, der eine gewinnt, was der andere verliert. Für die ersten beiden gibt es eigene Stücke der Reihe.
* Die Kurven t^p sind eine Wahl der Demo, keine Messung an echten Ausschreibungen. Das Beispiel ist erfunden.

## Verifikation

* **Beispiel von Hand** (`tests/test_algorithm.py`), Ränder (`tests/test_edge_cases.py`), die Zahlen dieser README (`tests/test_claims.py`).
* **Unabhängiger Rechenweg** (`tests/test_oracle_lautes_duell.py`): das Duell als Nullsummenspiel auf einem Zeitraster mit linearem Programm, und der sichere Anteil durch Durchprobieren aller Gegenzeiten.
* **Oberfläche:** AppTest für jeden Knopf und Regler, Layout, Presets, Verdikte.

## Dateistruktur

| Datei | Zweck |
|---|---|
| `app.py` | Streamlit-App |
| `ldu_algorithm.py` | Auszahlung, bester Zeitpunkt, sicherer Anteil |
| `ldu_constants.py` | Kurven, Presets, Farben |
| `ldu_evaluation.py` | Kennzahlen, Tabellen, Verdikte |
| `ldu_visualization.py` | das Bild „sicherer Anteil über dem Zeitpunkt“ |
| `ldu_presets.py`, `ldu_layout.py`, `modul_frisch.py` | Adresszeile, Presets, fester Kopf, Nachladen nach Updates |
| `tests/` | Tests |

## Lokal ausführen

```bash
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate

pip install -r requirements.txt
streamlit run app.py
```

## Tests ausführen

```bash
pip install -r requirements-dev.txt
pytest tests/ -v
```

## Literatur

* Y. Teraoka: 決闘のゲーム理論 (Spieltheorie des Duells), *RIMS Kokyuroku* 1802 (2012), S. 172–178 (japanisch).

---

Diese Demo ist Teil des Portfolios von [Sebastian Hanisch](https://sebastianhanisch.net) – Operations Research und Machine Learning ([Über mich](https://sebastianhanisch.net/ueber-mich.html)). Mehr zu den Demos: [Interaktive Demos](https://sebastianhanisch.net/demos.html).
