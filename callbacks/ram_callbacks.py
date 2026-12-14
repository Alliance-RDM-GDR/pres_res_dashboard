
import pandas as pd
from dash import Input, Output

from components.charts import (
    create_grouped_bar_chart,
    create_ram_radar_chart,
)


def register_ram_callbacks(app, df):

    df = df.copy()
    df["assessment_date"] = pd.to_datetime(
        df["assessment_date"]
    )

    assessments = (
        df[["assessment_id", "assessment_date"]]
        .drop_duplicates()
        .sort_values("assessment_date")
        .reset_index(drop=True)
    )

    @app.callback(
        [
            Output("ram-scores-chart", "figure"),
            Output("ram-assessment-date", "children"),
            Output("ram-radar-chart", "figure"),
        ],
        Input("ram-assessment-dropdown", "value"),
    )
    def update_ram_scores(assessment_id):

        current_df = df[
            df["assessment_id"] == assessment_id
        ]

        selected_index = assessments[
            assessments["assessment_id"] == assessment_id
        ].index[0]

        previous_df = None

        if selected_index > 0:
            previous_id = assessments.loc[
                selected_index - 1,
                "assessment_id",
            ]

            previous_df = df[
                df["assessment_id"] == previous_id
            ]

        bar_fig = create_grouped_bar_chart(
            df=current_df,
            x_col="capability_id",
            y_cols=["current_level", "target_level"],
            x_title="Capability",
            y_title="Maturity Level",
        )

        bar_fig.update_yaxes(
            range=[0, 4],
            dtick=1,
        )

        radar_fig = create_ram_radar_chart(
            current_df,
            previous_df,
        )

        assessment_date = current_df[
            "assessment_date"
        ].iloc[0]

        return (
            bar_fig,
            f"Assessment date: {assessment_date:%B %d, %Y}",
            radar_fig,
        )
