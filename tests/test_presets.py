"""Presets: Vollständigkeit, gültige Werte, Standard-Preset = Standardeinstellungen."""

import ldu_constants as C
import ldu_evaluation as ev
import ldu_presets as P


def test_jedes_preset_hat_hilfe_und_alle_schluessel():
    assert set(C.PRESETS) == set(C.PRESET_HELP)
    for name, preset in C.PRESETS.items():
        assert set(preset) == set(P.PRESET_KEYS), name
        assert C.PRESET_HELP[name]


def test_preset_werte_sind_gueltig():
    for preset in C.PRESETS.values():
        assert preset["pa"] in C.P_WERTE and preset["pb"] in C.P_WERTE and 0 <= preset["x"] <= 1


def test_erstes_preset_ist_der_standard():
    erstes = C.PRESETS[next(iter(C.PRESETS))]
    assert ev.Settings(**erstes) == ev.Settings()


def test_setting_specs_decken_jedes_preset():
    assert set(P.PRESET_KEYS.values()) == set(P.SETTING_SPECS)


def test_jede_kurve_hat_einen_namen():
    assert set(C.KURVEN_NAMEN) == set(C.P_WERTE)


def test_preset_hilfetexte_passen_zu_den_werten():
    assert "0,50" in C.PRESET_HELP["A ist besser"] and C.PRESETS["A ist besser"]["x"] == 0.5
    assert C.PRESETS["Gleich gut"]["pa"] == C.PRESETS["Gleich gut"]["pb"] == 1.0
    assert C.PRESETS["A ist schwächer"]["pa"] > C.PRESETS["A ist schwächer"]["pb"]
    assert C.PRESETS["A ist besser"]["pa"] < C.PRESETS["A ist besser"]["pb"]
    assert C.PRESETS["Beide früh stark"]["pa"] == 0.5
