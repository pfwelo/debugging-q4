import random
from datetime import datetime as dt

import numpy as np
import pandas as pd
from dash import Dash, dcc, html, Input, Output

# Generate sample data similar to 'patient wait time' and 'satisfactory score'
rng = np.random.default_rng(42)
n = 120
df = pd.DataFrame({
    "patient_id": np.arange(1, n + 1),
    "admit_source": rng.choice(["ER", "Referral", "Transfer"], size=n),
    "admit_date": pd.to_datetime(rng.choice(pd.date_range("2014-01-01", periods=90), size=n)),
    "wait_time_min": np.clip(rng.normal(45, 20, size=n), 0, None).round(1),
    "satisfaction": np.clip(rng.normal(82, 8, size=n), 50, 100).round(1),
})

admit_list = sorted(df["admit_source"].unique())

def make_scatter(filtered):
    return {
        "data": [{
            "x": filtered["wait_time_min"],
            "y": filtered["satisfaction"],
            "mode": "markers",
            "marker": {
                "size": 10,
                "line": {"width": 1, "color": "#ffffff"},
                "color": "#2c82ff"
            },
            "hoverinfo": "text",
            "text": [
                f"ID: {pid}<br>Wait: {wt} min<br>Satisfaction: {sat}"
                for pid, wt, sat in zip(filtered["patient_id"], filtered["wait_time_min"], filtered["satisfaction"])
            ],
            "customdata": filtered["patient_id"],
        }],
        "layout": {
            "title": "Patient Wait Time vs Satisfaction",
            "xaxis": {"title": "Wait Time (min)"},
            "yaxis": {"title": "Satisfaction Score"},
            "hovermode": "closest",
            "margin": {"l": 40, "r": 20, "t": 50, "b": 40},
        },
    }

app = Dash(__name__)
app.title = "CCHC Q4"

app.layout = html.Div(
    [
        html.H2("Patient Wait Time and Satisfaction"),
        html.P("Select Admit Date Range"),
        dcc.DatePickerRange(
            id="date-range",
            start_date=df["admit_date"].min().date(),
            end_date=df["admit_date"].max().date(),
            initial_visible_month=dt(2014, 1, 1),
        ),
        html.Br(),
        html.Br(),
        html.P("Select Admit Source"),
        dcc.Dropdown(
            id="admit-select",
            options=[{"label": i, "value": i} for i in admit_list],
            value=admit_list[:],
            multi=True,
        ),
        html.Hr(),
        html.Div(id="wait_time_table"),
        dcc.Graph(id="scatter-graph"),
    ]
)

@app.callback(
    Output("wait_time_table", "children"),
    Output("scatter-graph", "figure"),
    Input("date-range", "start_date"),
    Input("date-range", "end_date"),
    Input("admit-select", "value"),
)
def update(start_date, end_date, admit_values):
    filt = df[
        (df["admit_date"] >= pd.to_datetime(start_date)) &
        (df["admit_date"] <= pd.to_datetime(end_date)) &
        (df["admit_source"].isin(admit_values))
    ].copy()

    # Simple HTML table
    header = html.Tr([html.Th(c) for c in ["patient_id","admit_source","admit_date","wait_time_min","satisfaction"]])
    rows = [
        html.Tr([
            html.Td(str(row["patient_id"])),
            html.Td(row["admit_source"]),
            html.Td(row["admit_date"].date().isoformat()),
            html.Td(f"{row['wait_time_min']}"),
            html.Td(f"{row['satisfaction']}"),
        ]) for _, row in filt.head(20).iterrows()
    ]
    table = html.Table([header] + rows, style={"width":"100%","borderCollapse":"collapse"}, className="table")

    fig = make_scatter(filt)
    return table, fig

if __name__ == "__main__":
    app.run_server(debug=True, host="0.0.0.0", port=10030)
