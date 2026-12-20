"""Titanic Data Exploration Dashboard — interactive EDA with Plotly Dash.

Run from this folder:
    pip install -r ../requirements.txt
    python app.py
Then open http://127.0.0.1:8051

Data: ../../preprocessing/data/titanic.csv (already in this repo).
Pick any numeric/categorical columns for the axes and colour, switch chart
type, and read the summary statistics and correlation heatmap — every control
is wired through Dash callbacks.
"""

from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, dash_table, dcc, html

DATA_PATH = (
    Path(__file__).resolve().parents[2] / "preprocessing" / "data" / "titanic.csv"
)

NUMERIC = ["Age", "Fare", "SibSp", "Parch", "Pclass", "Survived"]
CATEGORICAL = ["Sex", "Pclass", "Embarked", "Survived"]
LABELS = {
    "Age": "Age",
    "Fare": "Fare (£)",
    "SibSp": "Siblings/spouses aboard",
    "Parch": "Parents/children aboard",
    "Pclass": "Ticket class",
    "Survived": "Survived (1 = yes)",
    "Sex": "Sex",
    "Embarked": "Port of embarkation",
}

PANEL = {
    "padding": "16px",
    "border": "1px solid #d9dee6",
    "borderRadius": "10px",
    "backgroundColor": "#ffffff",
    "marginBottom": "16px",
}


def load_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH)
    df["SurvivedLabel"] = df["Survived"].map({0: "Did not survive", 1: "Survived"})
    return df


DF = load_data()


def dropdown(control_id, label, options, value):
    return html.Div(
        [
            html.Label(label, style={"fontWeight": "600", "fontSize": "14px"}),
            dcc.Dropdown(
                id=control_id,
                options=[{"label": LABELS.get(o, o), "value": o} for o in options],
                value=value,
                clearable=False,
            ),
        ],
        style={"flex": "1", "minWidth": "180px"},
    )


app = Dash(__name__, title="Titanic Data Exploration Dashboard")
server = app.server

survival_rate = DF["Survived"].mean() * 100

app.layout = html.Div(
    [
        html.H1("Titanic Data Exploration Dashboard"),
        html.P(
            f"{len(DF):,} passengers · overall survival rate {survival_rate:.1f}% · "
            "choose columns and a chart type to explore what separated survivors "
            "from non-survivors."
        ),
        html.Div(
            [
                html.Div(
                    [
                        dropdown("x-col", "X axis", NUMERIC + CATEGORICAL, "Age"),
                        dropdown("y-col", "Y axis", NUMERIC, "Fare"),
                        dropdown("color-col", "Colour by", CATEGORICAL, "Survived"),
                        html.Div(
                            [
                                html.Label(
                                    "Chart type",
                                    style={"fontWeight": "600", "fontSize": "14px"},
                                ),
                                dcc.RadioItems(
                                    id="chart-type",
                                    options=[
                                        {"label": "Scatter", "value": "scatter"},
                                        {"label": "Box", "value": "box"},
                                        {"label": "Histogram", "value": "histogram"},
                                        {"label": "Bar (mean Y by X)", "value": "bar"},
                                    ],
                                    value="scatter",
                                    inline=True,
                                ),
                            ],
                            style={"flex": "1", "minWidth": "220px"},
                        ),
                    ],
                    style={"display": "flex", "gap": "20px", "flexWrap": "wrap"},
                )
            ],
            style=PANEL,
        ),
        dcc.Graph(id="main-chart"),
        html.Div(
            [
                html.Div(
                    [html.H3("Summary statistics"), html.Div(id="stats-table")],
                    style={**PANEL, "flex": "1 1 460px"},
                ),
                html.Div(
                    [html.H3("Correlation heatmap (numeric)"), dcc.Graph(id="corr-heatmap")],
                    style={**PANEL, "flex": "1 1 460px"},
                ),
            ],
            style={"display": "flex", "gap": "16px", "flexWrap": "wrap"},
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


def build_chart(chart_type, x_col, y_col, color_col):
    df = DF.dropna(subset=[x_col, y_col])
    if chart_type == "box":
        return px.box(df, x=x_col, y=y_col, color=color_col, labels=LABELS,
                      title=f"{LABELS[y_col]} by {LABELS.get(x_col, x_col)}")
    if chart_type == "histogram":
        return px.histogram(df, x=x_col, color=color_col, nbins=30, barmode="overlay",
                            opacity=0.65, labels=LABELS,
                            title=f"Distribution of {LABELS.get(x_col, x_col)}")
    if chart_type == "bar":
        grouped = df.groupby(x_col, observed=True)[y_col].mean().reset_index()
        return px.bar(grouped, x=x_col, y=y_col, labels=LABELS,
                      title=f"Mean {LABELS[y_col]} by {LABELS.get(x_col, x_col)}")
    return px.scatter(df, x=x_col, y=y_col, color=color_col, opacity=0.65,
                      labels=LABELS,
                      title=f"{LABELS[y_col]} vs {LABELS.get(x_col, x_col)}")


@app.callback(
    Output("main-chart", "figure"),
    Input("chart-type", "value"),
    Input("x-col", "value"),
    Input("y-col", "value"),
    Input("color-col", "value"),
)
def update_chart(chart_type, x_col, y_col, color_col):
    return build_chart(chart_type, x_col, y_col, color_col)


@app.callback(Output("stats-table", "children"), Input("x-col", "value"), Input("y-col", "value"))
def update_stats(x_col, y_col):
    cols = list(dict.fromkeys([c for c in (x_col, y_col) if c in NUMERIC]))
    stats = DF[cols].describe().T[["count", "mean", "std", "min", "50%", "max"]]
    stats = stats.round(2).reset_index().rename(columns={"index": "Column", "50%": "median"})
    return dash_table.DataTable(
        data=stats.to_dict("records"),
        columns=[{"name": c, "id": c} for c in stats.columns],
        style_cell={"textAlign": "center", "fontFamily": "Arial", "fontSize": "13px"},
        style_header={"fontWeight": "700", "backgroundColor": "#eef2f7"},
    )


@app.callback(Output("corr-heatmap", "figure"), Input("x-col", "value"))
def update_heatmap(_):
    corr = DF[NUMERIC].corr(numeric_only=True)
    return px.imshow(
        corr,
        text_auto=".2f",
        color_continuous_scale="RdBu_r",
        zmin=-1,
        zmax=1,
        labels={"color": "Pearson r"},
        title="Pearson correlation",
    )


if __name__ == "__main__":
    app.run(debug=True, port=8051)
