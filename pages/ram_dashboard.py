import dash
from dash import html, dcc
import dash_bootstrap_components as dbc

from dash import html, callback, Output, Input

from utils.data_loader import load_dpc_ram_data

from components.dpc_ram_tabs import (
    ram_scores
)

# ------------------------------------
# Register page
# ------------------------------------
dash.register_page(__name__, path="/dpc-ram", name="DPC RAM Assessments")

# ---------------------------------------------------
# Load Data
# ---------------------------------------------------
df = load_dpc_ram_data()

# ---------------------------------------------------
# Tab Definitions
# ---------------------------------------------------
RAM_TABS = [
    {"label": "DPC RAM Scores", "value": "ram_scores"},
]

# ---------------------------------------------------
# Page Layout
# ---------------------------------------------------
layout = dbc.Container(
    [
        html.H1(
            "DPC RAM Assessments",
            className="mb-3"
        ),

        dbc.Tabs(
            [
                dbc.Tab(
                    label=tab["label"],
                    tab_id=tab["value"]
                )
                for tab in RAM_TABS
            ],
            id="ram-tabs",
            active_tab="ram_scores",
        ),

        dbc.Row(
          [
            dbc.Col(
                html.Div(
                    id="ram-tab-content",
                    className="mt-4"
                )
            )
          ]
        ),

    ],
    fluid=True,
)


# ---------------------------------------------------
# Tab Callback
# ---------------------------------------------------
@callback(
    Output(
        "ram-tab-content",
        "children"
    ),
    Input(
        "ram-tabs",
        "active_tab"
    )
)
def render_ram_tab(active_tab):

    if active_tab == "ram_scores":
        return ram_scores.layout(df)