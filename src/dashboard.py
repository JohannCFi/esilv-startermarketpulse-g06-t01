"""MarketPulse final dashboard (TD11): renders the shared market snapshot."""
import sys

from dash import Dash, dcc, html
import plotly.graph_objects as go

import main as mp

CARD_STYLE = {
    "border": "1px solid #d0d7de",
    "borderRadius": "8px",
    "padding": "12px 16px",
    "minWidth": "190px",
}


def card(label, value):
    return html.Div(
        [
            html.Div(label, style={"fontSize": "13px", "color": "#57606a"}),
            html.Div(value, style={"fontSize": "20px", "fontWeight": "600"}),
        ],
        style=CARD_STYLE,
    )


def base_100_figure(snapshot):
    figure = go.Figure()
    for key in ("instrument_base_100", "benchmark_base_100"):
        series = snapshot[key]
        figure.add_trace(
            go.Scatter(
                x=[row["date"] for row in series],
                y=[row["value"] for row in series],
                mode="lines+markers",
                name=series[0]["ticker"],
            )
        )
    figure.add_hline(y=100, line_dash="dot", line_color="gray")
    figure.update_layout(
        title="Base 100 comparison",
        xaxis_title="Date",
        yaxis_title="Base 100",
        template="plotly_white",
    )
    return figure


def create_app(snapshot):
    instrument = snapshot["instrument"]
    benchmark = snapshot["benchmark"]
    app = Dash(__name__)
    app.layout = html.Div(
        [
            html.H1("MarketPulse"),
            html.Div(f"Data source: {snapshot['provider']}"),
            html.Div(
                f"Common period: {instrument['start_date']} to {instrument['end_date']}"
            ),
            html.Br(),
            html.Div(
                [
                    card("Instrument", f"{instrument['ticker']} - {instrument['name']}"),
                    card("Benchmark", f"{benchmark['ticker']} - {benchmark['name']}"),
                    card("Lookback", snapshot["lookback"]),
                    card("Interval", snapshot["interval"]),
                ],
                style={"display": "flex", "gap": "12px", "flexWrap": "wrap"},
            ),
            html.Br(),
            html.Div(
                [
                    card(
                        f"{instrument['ticker']} return",
                        f"{snapshot['instrument_return']:+.2f}%",
                    ),
                    card(
                        f"{benchmark['ticker']} return",
                        f"{snapshot['benchmark_return']:+.2f}%",
                    ),
                    card(
                        "Relative performance",
                        f"{snapshot['relative_performance']:+.2f} pp",
                    ),
                ],
                style={"display": "flex", "gap": "12px", "flexWrap": "wrap"},
            ),
            dcc.Graph(figure=base_100_figure(snapshot)),
        ],
        style={"fontFamily": "sans-serif", "maxWidth": "1000px", "margin": "24px auto"},
    )
    return app


if __name__ == "__main__":
    try:
        snapshot = mp.build_market_snapshot()
    except ValueError as error:
        print(error)
        sys.exit(1)
    create_app(snapshot).run(host="0.0.0.0", port=8050, debug=False)
