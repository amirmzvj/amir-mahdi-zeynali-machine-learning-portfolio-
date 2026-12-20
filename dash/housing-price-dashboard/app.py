"""California Housing Dashboard — interactive exploration + live ML prediction.

Run from this folder:
    pip install -r ../requirements.txt
    python app.py
Then open http://127.0.0.1:8050

Data: ../../machine-learning/data/california_housing.csv (already in this repo).
The prediction model (HistGradientBoostingRegressor) is trained once at startup
on an 80/20 split; the held-out R²/MAE shown in the app are computed honestly
on the test split, never on training data.
"""

from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, dcc, html
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

DATA_PATH = (
    Path(__file__).resolve().parents[2]
    / "machine-learning"
    / "data"
    / "california_housing.csv"
)

FEATURES = [
    "MedInc",
    "HouseAge",
    "AveRooms",
    "AveBedrms",
    "Population",
    "AveOccup",
    "Latitude",
    "Longitude",
]
TARGET = "MedHouseVal"  # median house value, in $100k units

LABELS = {
    "MedInc": "Median income ($10k)",
    "HouseAge": "House age (years)",
    "AveRooms": "Avg rooms",
    "AveBedrms": "Avg bedrooms",
    "Population": "Population",
    "AveOccup": "Avg occupancy",
    "Latitude": "Latitude",
    "Longitude": "Longitude",
    "MedHouseVal": "Median house value ($100k)",
}


def load_data() -> pd.DataFrame:
    return pd.read_csv(DATA_PATH)


def train_model(df: pd.DataFrame):
    """Train on 80%, evaluate on the held-out 20%. Returns (model, r2, mae)."""
    X_train, X_test, y_train, y_test = train_test_split(
        df[FEATURES], df[TARGET], test_size=0.2, random_state=42
    )
    model = HistGradientBoostingRegressor(random_state=42)
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    return model, r2_score(y_test, pred), mean_absolute_error(y_test, pred)


DF = load_data()
MODEL, MODEL_R2, MODEL_MAE = train_model(DF)

CARD = {
    "flex": "1",
    "minWidth": "150px",
    "padding": "14px",
    "border": "1px solid #d9dee6",
    "borderRadius": "10px",
    "backgroundColor": "#ffffff",
    "textAlign": "center",
}
PANEL = {
    "padding": "16px",
    "border": "1px solid #d9dee6",
    "borderRadius": "10px",
    "backgroundColor": "#ffffff",
    "marginBottom": "16px",
}


def kpi_cards(df: pd.DataFrame):
    cards = [
        ("Districts shown", f"{len(df):,}"),
        ("Median value", f"${df[TARGET].median() * 100:,.0f}k"),
        ("Median income", f"${df['MedInc'].median() * 10:,.1f}k"),
        ("Median house age", f"{df['HouseAge'].median():.0f} yrs"),
    ]
    return [
        html.Div(
            [
                html.Div(label, style={"color": "#5b6b82", "fontSize": "13px"}),
                html.Div(value, style={"fontSize": "22px", "fontWeight": "700"}),
            ],
            style=CARD,
        )
        for label, value in cards
    ]


def slider_block(slider_id, label, series, step=None):
    lo, hi = float(series.min()), float(series.max())
    if step is None:
        step = round((hi - lo) / 100, 3) or 0.1
    return html.Div(
        [
            html.Label(label, style={"fontWeight": "600", "fontSize": "14px"}),
            dcc.RangeSlider(
                id=slider_id,
                min=lo,
                max=hi,
                step=step,
                value=[lo, hi],
                tooltip={"placement": "bottom", "always_visible": False},
            ),
        ],
        style={"flex": "1", "minWidth": "220px"},
    )


def prediction_slider(feature):
    series = DF[feature]
    lo, hi, med = float(series.min()), float(series.max()), float(series.median())
    step = round((hi - lo) / 100, 3) or 0.1
    return html.Div(
        [
            html.Label(LABELS[feature], style={"fontSize": "13px", "fontWeight": "600"}),
            dcc.Slider(
                id=f"pred-{feature}",
                min=lo,
                max=hi,
                step=step,
                value=med,
                tooltip={"placement": "bottom", "always_visible": False},
            ),
        ],
        style={"flex": "1 1 220px"},
    )


app = Dash(__name__, title="California Housing Dashboard")
server = app.server

app.layout = html.Div(
    [
        html.H1("California Housing Dashboard"),
        html.P(
            "Explore 20,640 California districts, filter them interactively, "
            "and predict median house value with a gradient-boosting model "
            f"(held-out test R² = {MODEL_R2:.3f}, MAE = ${MODEL_MAE * 100:,.1f}k)."
        ),
        html.Div(
            id="kpi-row",
            style={"display": "flex", "gap": "12px", "flexWrap": "wrap", "marginBottom": "16px"},
        ),
        html.Div(
            [
                html.H3("Filters"),
                html.Div(
                    [
                        slider_block("income-range", "Median income ($10k)", DF["MedInc"]),
                        slider_block("age-range", "House age (years)", DF["HouseAge"], step=1),
                        slider_block("rooms-range", "Avg rooms", DF["AveRooms"]),
                    ],
                    style={"display": "flex", "gap": "24px", "flexWrap": "wrap"},
                ),
            ],
            style=PANEL,
        ),
        html.Div(
            [
                dcc.Graph(id="map-scatter", style={"flex": "1 1 520px"}),
                dcc.Graph(id="value-hist", style={"flex": "1 1 380px"}),
            ],
            style={"display": "flex", "gap": "16px", "flexWrap": "wrap"},
        ),
        html.Div(
            [
                html.H3("Predict a district's median house value"),
                html.P(
                    "Move the sliders; the prediction updates live. "
                    "Defaults are the dataset medians."
                ),
                html.Div(
                    [prediction_slider(f) for f in FEATURES],
                    style={"display": "flex", "gap": "20px", "flexWrap": "wrap"},
                ),
                html.Div(
                    id="prediction-output",
                    style={"fontSize": "24px", "fontWeight": "700", "marginTop": "10px"},
                ),
            ],
            style=PANEL,
        ),
    ],
    style={
        "fontFamily": "Arial, sans-serif",
        "maxWidth": "1180px",
        "margin": "0 auto",
        "padding": "20px",
        "backgroundColor": "#f5f7fa",
    },
)


def filter_data(income, age, rooms) -> pd.DataFrame:
    mask = (
        DF["MedInc"].between(*income)
        & DF["HouseAge"].between(*age)
        & DF["AveRooms"].between(*rooms)
    )
    return DF[mask]


@app.callback(
    Output("kpi-row", "children"),
    Output("map-scatter", "figure"),
    Output("value-hist", "figure"),
    Input("income-range", "value"),
    Input("age-range", "value"),
    Input("rooms-range", "value"),
)
def update_exploration(income, age, rooms):
    df = filter_data(income, age, rooms)
    sample = df.sample(min(len(df), 4000), random_state=42) if len(df) else df
    map_fig = px.scatter(
        sample,
        x="Longitude",
        y="Latitude",
        color=TARGET,
        size="Population",
        size_max=14,
        color_continuous_scale="Viridis",
        labels=LABELS,
        title=f"Districts by location ({len(df):,} after filters)",
        opacity=0.65,
    )
    hist_fig = px.histogram(
        df,
        x=TARGET,
        nbins=40,
        labels=LABELS,
        title="Distribution of median house value",
    )
    return kpi_cards(df) if len(df) else [html.Div("No districts match.", style=CARD)], map_fig, hist_fig


@app.callback(
    Output("prediction-output", "children"),
    [Input(f"pred-{f}", "value") for f in FEATURES],
)
def update_prediction(*values):
    row = pd.DataFrame([dict(zip(FEATURES, values))])
    pred = float(MODEL.predict(row)[0])
    return f"Predicted median house value: ${pred * 100:,.0f}k"


if __name__ == "__main__":
    app.run(debug=True, port=8050)
