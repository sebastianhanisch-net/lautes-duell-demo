"""Das eine Bild: sicherer Anteil von A über dem Zeitpunkt. Achsen gesperrt."""

import numpy as np
import plotly.graph_objects as go

import ldu_algorithm as A
import ldu_constants as C


def bild_anteil(pa, pb, x, t_stern):
    t = np.linspace(0, 1, 401)
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=t, y=100 * A.quote(t, pa), name="Chance von A: A(t)", mode="lines", line={"color": C.COLOR_A, "dash": "dot", "width": 2},
        hovertemplate="t = %{x:.2f}: %{y:.1f} %<extra>A(t)</extra>",
    ))
    fig.add_trace(go.Scatter(
        x=t, y=100 * (1 - A.quote(t, pb)), name="B scheitert: 1 − B(t)", mode="lines", line={"color": C.COLOR_B, "dash": "dot", "width": 2},
        hovertemplate="t = %{x:.2f}: %{y:.1f} %<extra>1 − B(t)</extra>",
    ))
    fig.add_trace(go.Scatter(
        x=t, y=100 * A.sicherer_anteil(t, pa, pb), name="sicherer Anteil von A", mode="lines", line={"color": C.COLOR_SICHER, "width": 5},
        hovertemplate="t = %{x:.2f}: %{y:.1f} %<extra>sicher</extra>",
    ))
    y_stern = 100 * float(A.sicherer_anteil(t_stern, pa, pb))
    y_x = 100 * float(A.sicherer_anteil(x, pa, pb))
    fig.add_trace(go.Scatter(
        x=[t_stern], y=[y_stern], name="bester Zeitpunkt", mode="markers", marker={"size": 13, "color": C.COLOR_SICHER, "symbol": "star"},
        hovertemplate="bester Zeitpunkt t = %{x:.3f}: %{y:.1f} %<extra></extra>",
    ))
    fig.add_trace(go.Scatter(
        x=[x], y=[y_x], name="A legt vor bei", mode="markers", marker={"size": 11, "color": "#d62728"},
        hovertemplate="gewählt t = %{x:.2f}: %{y:.1f} % sicher<extra></extra>",
    ))
    fig.add_vline(x=t_stern, line_width=1, line_dash="dash", line_color="rgba(128,128,128,0.8)")
    fig.update_layout(
        height=420, margin={"l": 10, "r": 10, "t": 20, "b": 10},
        legend={"orientation": "h", "y": -0.22, "x": 0},
        xaxis={"title": "Zeitpunkt t (0 = heute, 1 = Stichtag)", "fixedrange": True, "range": [0, 1]},
        yaxis={"title": "Anteil an den Aufträgen in %", "fixedrange": True, "range": [0, 102]},
    )
    return fig
