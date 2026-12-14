import dash_bootstrap_components as dbc
from dash import html, dcc

from components.charts import (
    create_grouped_bar_chart,
    create_ram_radar_chart,
    create_ram_capability_sparklines,
)

# ---------------------------------------------------
# Format Levels Layout
# ---------------------------------------------------
def layout(df):

    sparklines = create_ram_capability_sparklines(df)

    # Get available assessment rounds
    assessments = (
        df[["assessment_id", "assessment_date"]]
        .drop_duplicates()
        .sort_values("assessment_date", ascending=False)
    )

    options = [
        {
            "label": row["assessment_date"],
            "value": row["assessment_id"],
        }
        for _, row in assessments.iterrows()
    ]

    default_assessment = options[0]["value"] if options else None

    # Filter initial assessment
    filtered_df = df[df["assessment_id"] == default_assessment]
    scores_fig = create_grouped_bar_chart(
        df=filtered_df,
        x_col="capability_id",
        y_cols=["current_level", "target_level"],
        x_title="Capability",
        y_title="Level",
    )

    scores_fig.update_yaxes(
        range=[0, 4],
        dtick=1,
    )

    return dbc.Container(
        [
            dbc.Row(
                [
                    dbc.Col(
                        [
                            html.Label("Select Assessment"),
                            dcc.Dropdown(
                                id="ram-assessment-dropdown",
                                options=options,
                                value=default_assessment,
                                clearable=False,
                            ),
                        ],
                        width=4,
                    ),
                ],
                className="mb-3",
            ),
            dbc.Row(
                [
                    dbc.Col(
                        dbc.Card(
                            [
                                dbc.CardHeader(
                                    [
                                        html.Span("DPC RAM: Current vs Target"),
                                        html.Span(
                                            id="ram-assessment-date",
                                            className="float-end text-muted",
                                        ),
                                    ]
                                ),
                                dbc.CardBody(
                                    dcc.Graph(
                                        id="ram-scores-chart",
                                        figure=scores_fig,
                                    )
                                ),
                            ]
                        ),
                        width=12,
                    ),
                ],
                className="mb-4",
            ),
            dbc.Row(
                [
                    dbc.Col(
                        dbc.Card(
                            [
                                dbc.CardHeader("Maturity Profile Changes"),
                                dbc.CardBody(
                                    dcc.Graph(
                                        id="ram-radar-chart",
                                        figure=create_ram_radar_chart(df),
                                        config={"displayModeBar": False},
                                    )
                                ),
                            ]
                        ),
                        md=7,
                    ),
                ],
                className="mb-4",
            ),
            html.Div(
                     html.H2(
                            "Capability Progress Over Time",
                            className="mb-3 mt-4 h4",
                        ),
            ),
            dbc.Row(
                [
                    dbc.Col(
                        dbc.Card(
                            [
                                dbc.CardHeader(capability),
                                dbc.CardBody(
                                    [
                                        dcc.Graph(
                                            figure=figure,
                                            config={"displayModeBar": False},
                                        ),
                                    ]
                                )
                            ],
                            className="h-100",
                        ),
                        md=4,
                        lg=3,
                    )
                    for capability, figure in sparklines.items()
                ],
                className="g-3",
            ),
        ],
        fluid=True,
    )
