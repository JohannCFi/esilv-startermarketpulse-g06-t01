"""MarketPulse final dashboard: instrument vs benchmark, built with Dash."""
from dash import Dash, dcc, html
import plotly.graph_objects as go

import main as mp
from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)

CARD_STYLE = {
    "border": "1px solid #d0d7de",
    "borderRadius": "8px",
    "padding": "12px 16px",
    "minWidth": "190px",
}


def build_view():
    """Fetch, align and compute every figure displayed on the dashboard."""
    instruments = mp.load_instruments()
    instrument = instruments["instrument"]
    benchmark = instruments["benchmark"]
    inst_prices, bench_prices = align_series(
        mp.fetch_prices(instrument),
        mp.fetch_prices(benchmark),
    )
    if len(inst_prices) < mp.MIN_COMMON_SESSIONS:
        raise SystemExit("Insufficient common sessions to build the dashboard.")
    inst_return = calculate_period_return(inst_prices)
    bench_return = calculate_period_return(bench_prices)
    return {
        "instrument": instrument,
        "benchmark": benchmark,
        "inst_return": inst_return,
        "bench_return": bench_return,
        "relative": calculate_relative_performance(inst_return, bench_return),
        "inst_base": calculate_base_100(inst_prices),
        "bench_base": calculate_base_100(bench_prices),
        "start": inst_prices[0]["date"],
        "end": inst_prices[-1]["date"],
    }


def card(label, value):
    return html.Div(
        [
            html.Div(label, style={"fontSize": "13px", "color": "#57606a"}),
            html.Div(value, style={"fontSize": "20px", "fontWeight": "600"}),
        ],
        style=CARD_STYLE,
    )


def base_100_figure(view):
    figure = go.Figure()
    for key in ("inst_base", "bench_base"):
        series = view[key]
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


def create_app(view):
    instrument = view["instrument"]
    benchmark = view["benchmark"]
    app = Dash(__name__)
    app.layout = html.Div(
        [
            html.H1("MarketPulse"),
            html.Div(f"Data source: {mp.PROVIDER_LABEL}"),
            html.Div(f"Common period: {view['start']} to {view['end']}"),
            html.Br(),
            html.Div(
                [
                    card("Instrument", f"{instrument['ticker']} - {instrument['name']}"),
                    card("Benchmark", f"{benchmark['ticker']} - {benchmark['name']}"),
                    card("Lookback", mp.LOOKBACK_LABEL),
                    card("Interval", mp.INTERVAL_LABEL),
                ],
                style={"display": "flex", "gap": "12px", "flexWrap": "wrap"},
            ),
            html.Br(),
            html.Div(
                [
                    card(f"{instrument['ticker']} return", f"{view['inst_return']:+.2f}%"),
                    card(f"{benchmark['ticker']} return", f"{view['bench_return']:+.2f}%"),
                    card("Relative performance", f"{view['relative']:+.2f} pp"),
                ],
                style={"display": "flex", "gap": "12px", "flexWrap": "wrap"},
            ),
            dcc.Graph(figure=base_100_figure(view)),
        ],
        style={"fontFamily": "sans-serif", "maxWidth": "1000px", "margin": "24px auto"},
    )
    return app


if __name__ == "__main__":
    create_app(build_view()).run(host="0.0.0.0", port=8050, debug=False)
