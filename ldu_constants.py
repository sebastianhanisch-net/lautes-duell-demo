"""Regler-Werte, Beschriftungen, Presets und Farben."""

# Chance zu überzeugen zum Zeitpunkt t: t^p. Je größer p, desto kleiner die Chance vor dem Stichtag.
P_WERTE = (0.5, 1.0, 1.5, 2.0, 3.0)
KURVEN_NAMEN = {0.5: "sehr gut (√t)", 1.0: "gut (t)", 1.5: "mäßig (t^1,5)", 2.0: "schwach (t²)", 3.0: "sehr schwach (t³)"}
DEFAULT_PA, DEFAULT_PB = 1.0, 2.0
DEFAULT_X = 0.5
X_SCHRITT = 0.01
TOLERANZ = 0.005            # halber Reglerschritt: so nah gilt der Zeitpunkt als getroffen
ABWEICHUNGEN = (0.05, 0.1, 0.2)

COLOR_SICHER = "#2F6B65"
COLOR_A = "#4c78a8"
COLOR_B = "#c7702c"

_START = {"pa": DEFAULT_PA, "pb": DEFAULT_PB, "x": DEFAULT_X}
PRESETS = {
    "A ist besser": dict(_START),
    "Gleich gut": {**_START, "pa": 1.0, "pb": 1.0},
    "A ist schwächer": {**_START, "pa": 2.0, "pb": 1.0},
    "Beide früh stark": {**_START, "pa": 0.5, "pb": 0.5},
}
PRESET_HELP = {
    "A ist besser": "A überzeugt mit Chance t, B nur mit t². Der Regler steht zunächst bei 0,50.",
    "Gleich gut": "Beide überzeugen mit Chance t. Der beste Zeitpunkt ist die Mitte.",
    "A ist schwächer": "A überzeugt mit Chance t², B mit t.",
    "Beide früh stark": "Beide haben schon früh eine gute Chance (√t).",
}
