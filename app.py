import os
import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, dcc, html

AGG_RECORDS = [
    (1, '100 level', 'Faculty of Management and Social Sciences', 'On-campus', '40 001 --- 70 000', '51% --- 70%', '5 000 --- 10 000', '2 meals', 2, 'Yes', True, False, False),
    (1, '200 level', 'Faculty of Management and Social Sciences', 'On-campus', '20 000 --- 40 000', '51% --- 70%', 'Under 5 000', '3 meals', 3, 'Yes', True, False, False),
    (1, '200 level', 'Faculty of Natural and Applied Sciences', 'On-campus', '20 000 --- 40 000', 'More than 70%', 'Under 5 000', '2 meals', 2, 'Yes', True, True, False),
    (1, '200 level', 'Faculty of Natural and Applied Sciences', 'On-campus', 'Above 100 000', 'More than 70%', 'Under 5 000', '2 meals', 2, 'Yes', False, True, False),
    (1, '300 level', 'College of Medicine', 'On-campus', '70 001 --- 100 000', '51% --- 70%', 'Under 5 000', '2 meals', 2, 'Yes', False, True, False),
    (1, '300 level', 'Computing', 'On-campus', '40 001 --- 70 000', 'More than 70%', 'Under 5 000', '2 meals', 2, 'Yes', True, True, False),
    (1, '300 level', 'Computing', 'On-campus', 'Above 100 000', '51% --- 70%', 'Under 5 000', '1 meal', 1, 'Yes', True, False, False),
    (1, '300 level', 'Engineering', 'On-campus', '20 000 --- 40 000', '30% --- 50%', '10 001 --- 20 000', '2 meals', 2, 'Yes', True, False, False),
    (1, '300 level', 'Engineering', 'On-campus', '20 000 --- 40 000', '30% --- 50%', 'Under 5 000', '2 meals', 2, 'Yes', True, False, False),
    (1, '300 level', 'Engineering', 'On-campus', '40 001 --- 70 000', '51% --- 70%', 'Under 5 000', '2 meals', 2, 'Yes', True, False, False),
    (1, '300 level', 'Faculty of Humanities', 'On-campus', 'Under 20 000', 'More than 70%', '5 000 --- 10 000', '1 meal', 1, 'Yes', False, True, False),
    (1, '300 level', 'Faculty of Natural and Applied Sciences', 'On-campus', '20 000 --- 40 000', '30% --- 50%', 'Under 5 000', '1 meal', 1, 'Yes', True, False, False),
    (1, '300 level', 'Faculty of Natural and Applied Sciences', 'On-campus', '20 000 --- 40 000', '51% --- 70%', 'Under 5 000', '1 meal', 1, 'Yes', True, False, False),
    (1, '300 level', 'Faculty of Natural and Applied Sciences', 'On-campus', '20 000 --- 40 000', 'More than 70%', '10 001 --- 20 000', '2 meals', 2, 'Yes', True, True, True),
    (1, '300 level', 'Faculty of Natural and Applied Sciences', 'On-campus', '20 000 --- 40 000', 'More than 70%', 'Under 5 000', '2 meals', 2, 'Yes', False, True, False),
    (1, '300 level', 'Faculty of Natural and Applied Sciences', 'On-campus', '40 001 --- 70 000', '30% --- 50%', 'Under 5 000', '2 meals', 2, 'Yes', True, False, False),
    (1, '300 level', 'Faculty of Natural and Applied Sciences', 'On-campus', '40 001 --- 70 000', '51% --- 70%', 'Under 5 000', '2 meals', 2, 'Yes', True, True, False),
    (1, '300 level', 'Faculty of Natural and Applied Sciences', 'On-campus', '70 001 --- 100 000', '51% --- 70%', '10 001 --- 20 000', '2 meals', 2, 'Yes', True, True, False),
    (1, '300 level', 'Faculty of Natural and Applied Sciences', 'On-campus', '70 001 --- 100 000', '51% --- 70%', '5 000 --- 10 000', '2 meals', 2, 'Yes', False, True, False),
    (1, '300 level', 'Faculty of Natural and Applied Sciences', 'On-campus', '70 001 --- 100 000', 'More than 70%', 'Under 5 000', '1 meal', 1, 'Yes', True, False, False),
    (1, '300 level', 'Faculty of Natural and Applied Sciences', 'On-campus', '70 001 --- 100 000', 'More than 70%', 'Under 5 000', '2 meals', 2, 'Yes', True, False, False),
    (1, '300 level', 'Faculty of Natural and Applied Sciences', 'On-campus', 'Above 100 000', '30% --- 50%', 'Under 5 000', '3 meals', 3, 'Yes', True, False, False),
    (1, '300 level', 'Faculty of Natural and Applied Sciences', 'On-campus', 'Above 100 000', 'More than 70%', '10 001 --- 20 000', '3 meals', 3, 'Yes', True, False, False),
    (1, '300 level', 'Faculty of Natural and Applied Sciences', 'On-campus', 'Above 100 000', 'More than 70%', '5 000 --- 10 000', '2 meals', 2, 'Yes', True, False, False),
    (1, '300 level', 'Faculty of Natural and Applied Sciences', 'On-campus', 'Above 100 000', 'More than 70%', 'Above 35 000', '2 meals', 2, 'No', False, True, False),
    (1, '300 level', 'Faculty of Natural and Applied Sciences', 'On-campus', 'Under 20 000', '30% --- 50%', '5 000 --- 10 000', '2 meals', 2, 'Yes', True, False, False),
    (1, '300 level', 'Faculty of Natural and Applied Sciences', 'On-campus', 'Under 20 000', '30% --- 50%', '5 000 --- 10 000', '3 meals', 3, 'Yes', True, False, True),
    (1, '300 level', 'Faculty of Natural and Applied Sciences', 'On-campus', 'Under 20 000', '51% --- 70%', 'Under 5 000', '1 meal', 1, 'Yes', True, False, False),
    (1, '300 level', 'Faculty of Natural and Applied Sciences', 'On-campus', 'Under 20 000', 'Less than 30%', 'Under 5 000', '2 meals', 2, 'Yes', True, False, False),
    (1, '300 level', 'Faculty of Natural and Applied Sciences', 'On-campus', 'Under 20 000', 'More than 70%', 'Under 5 000', '1 meal', 1, 'Yes', False, False, True),
    (2, '300 level', 'Faculty of Natural and Applied Sciences', 'On-campus', 'Under 20 000', 'More than 70%', 'Under 5 000', '2 meals', 2, 'Yes', True, False, False),
    (1, '300 level', 'Faculty of Natural and Applied Sciences', 'On-campus', 'Under 20 000', 'More than 70%', 'Under 5 000', '2 meals', 2, 'Yes', True, True, False),
    (1, '300 level', 'Faculty of Pharmaceutical Sciences', 'On-campus', '20 000 --- 40 000', '51% --- 70%', '5 000 --- 10 000', '2 meals', 2, 'Yes', True, False, False),
    (1, '300 level', 'Faculty of Pharmaceutical Sciences', 'On-campus', '20 000 --- 40 000', 'More than 70%', 'Under 5 000', '2 meals', 2, 'No', True, True, False),
    (1, '300 level', 'Faculty of Pharmaceutical Sciences', 'On-campus', 'Above 100 000', '30% --- 50%', 'Under 5 000', '2 meals', 2, 'Yes', True, False, False),
    (1, '300 level', 'Unknown', 'On-campus', '20 000 --- 40 000', '51% --- 70%', '5 000 --- 10 000', '2 meals', 2, 'Yes', True, False, False),
    (1, '300 level', 'Unknown', 'On-campus', 'Above 100 000', 'More than 70%', '5 000 --- 10 000', '3 meals', 3, 'Yes', True, False, False),
    (1, '400 level', 'Faculty of Law', 'Off-campus', 'Above 100 000', 'More than 70%', '20 001 --- 35 000', 'More than 3 meals', 4, 'No', False, False, True),
    (1, '400 level', 'Faculty of Natural and Applied Sciences', 'On-campus', '20 000 --- 40 000', 'More than 70%', '5 000 --- 10 000', '2 meals', 2, 'Yes', True, False, False),
    (1, '400 level', 'Faculty of Natural and Applied Sciences', 'On-campus', '20 000 --- 40 000', 'More than 70%', 'Under 5 000', '1 meal', 1, 'Yes', True, False, False),
    (1, '400 level', 'Faculty of Natural and Applied Sciences', 'On-campus', 'Above 100 000', 'More than 70%', 'Unknown', '2 meals', 2, 'Yes', True, True, True),
    (1, '400 level', 'Faculty of Natural and Applied Sciences', 'On-campus', 'Under 20 000', '30% --- 50%', '5 000 --- 10 000', '1 meal', 1, 'Yes', True, False, False),
    (1, '400 level', 'Faculty of Natural and Applied Sciences', 'On-campus', 'Under 20 000', '51% --- 70%', 'Under 5 000', '2 meals', 2, 'Yes', True, True, False),
    (1, '500 level', 'Engineering', 'On-campus', '40 001 --- 70 000', '51% --- 70%', 'Under 5 000', '1 meal', 1, 'Yes', True, True, False),
]

COLS = [
    "count", "academic_level", "faculty", "residence",
    "monthly_allowance", "food_allowance_pct", "weekly_food_spend",
    "meals_per_day", "meals_per_day_num", "skipped_meal",
    "uses_vendors", "uses_cafeteria", "uses_delivery",
]
df = pd.DataFrame(AGG_RECORDS, columns=COLS)

LEVELS = ["100 level", "200 level", "300 level", "400 level", "500 level"]
FACULTIES = sorted(df["faculty"].unique().tolist())
RESIDENCES = sorted(df["residence"].unique().tolist())
ALLOWANCES = [
    "Under 20 000", "20 000 --- 40 000", "40 001 --- 70 000",
    "70 001 --- 100 000", "Above 100 000",
]
SPEND_ORDER = [
    "Under 5 000", "5 000 --- 10 000", "10 001 --- 20 000",
    "20 001 --- 35 000", "Above 35 000", "Unknown",
]
PCT_ORDER = ["Less than 30%", "30% --- 50%", "51% --- 70%", "More than 70%"]
MEAL_ORDER = ["1 meal", "2 meals", "3 meals", "More than 3 meals"]

CARD_STYLE = {
    "backgroundColor": "#ffffff",
    "borderRadius": "10px",
    "padding": "16px 18px",
    "boxShadow": "0 1px 3px rgba(0,0,0,0.08)",
}
KPI_STYLE = {
    "backgroundColor": "#ffffff",
    "borderRadius": "10px",
    "padding": "16px",
    "boxShadow": "0 1px 3px rgba(0,0,0,0.08)",
    "borderLeft": "4px solid #b85d19",
}
FINDING_STYLE = {
    "margin": "0 0 8px 0",
    "fontSize": "13.5px",
    "color": "#1e242b",
    "backgroundColor": "#f1eae1",
    "padding": "8px 10px",
    "borderRadius": "6px",
}


def style_fig(fig, height=350):
    fig.update_layout(
        template="plotly_white",
        height=height,
        margin=dict(l=35, r=20, t=45, b=35),
        font=dict(family="Segoe UI, Arial, sans-serif", size=12.5),
        paper_bgcolor="#ffffff",
        plot_bgcolor="#faf6f0",
    )
    return fig


def kpi_box(kpi_id, label):
    return html.Div([
        html.Div(id=kpi_id, style={"fontSize": "26px", "fontWeight": "700", "color": "#182b49"}),
        html.Div(label, style={"fontSize": "13px", "color": "#555e68", "marginTop": "4px"}),
    ], style=KPI_STYLE)


def question_card(code, question, finding, graph_id, extra_style=None):
    st = dict(CARD_STYLE)
    if extra_style:
        st.update(extra_style)
    return html.Div([
        html.Div(code, style={"fontSize": "12px", "fontWeight": "700", "color": "#b85d19"}),
        html.H3(question, style={"margin": "2px 0 6px 0", "fontSize": "16.5px", "color": "#182b49"}),
        html.P(finding, style=FINDING_STYLE),
        dcc.Graph(id=graph_id, config={"displaylogo": False}),
    ], style=st)


app = Dash(__name__, title="Group 6 | Student Food Spending & Cafeteria Use")
server = app.server

app.layout = html.Div(
    style={"backgroundColor": "#faf6f0", "minHeight": "100vh", "fontFamily": "Segoe UI, Arial, sans-serif", "color": "#1e242b"},
    children=[
        html.Div(
            style={"backgroundColor": "#182b49", "color": "#ffffff", "padding": "22px 32px", "borderBottom": "4px solid #b85d19"},
            children=[
                html.H1("Student Food Spending and Cafeteria Use at Veritas University", style={"margin": "0", "fontSize": "26px"}),
                html.P("SEN 381 Data Science Projects — Group 6 Interactive Findings Dashboard", style={"margin": "6px 0 0 0", "color": "#e6dcce", "fontSize": "14px"}),
            ],
        ),
        html.Div(
            style={"maxWidth": "1240px", "margin": "0 auto", "padding": "20px"},
            children=[
                html.Div(
                    style={"display": "grid", "gridTemplateColumns": "repeat(auto-fit, minmax(220px, 1fr))", "gap": "14px", "marginBottom": "18px"},
                    children=[
                        kpi_box("kpi-n", "Filtered Respondents"),
                        kpi_box("kpi-vendor", "Use Local / Campus Vendors"),
                        kpi_box("kpi-high-pct", "Spend >50% of Allowance on Food"),
                        kpi_box("kpi-skip", "Skipped a Meal (Past Week)"),
                    ],
                ),
                html.Div(
                    style={"backgroundColor": "#ffffff", "borderRadius": "10px", "padding": "16px 20px", "marginBottom": "18px", "boxShadow": "0 1px 3px rgba(0,0,0,0.08)", "display": "grid", "gridTemplateColumns": "repeat(auto-fit, minmax(220px, 1fr))", "gap": "16px"},
                    children=[
                        html.Div([
                            html.Label("Academic Level", style={"fontWeight": "600", "fontSize": "13px", "display": "block", "marginBottom": "6px", "color": "#182b49"}),
                            dcc.Dropdown(options=[{"label": x, "value": x} for x in LEVELS], value=LEVELS, multi=True, id="f-level"),
                        ]),
                        html.Div([
                            html.Label("Faculty", style={"fontWeight": "600", "fontSize": "13px", "display": "block", "marginBottom": "6px", "color": "#182b49"}),
                            dcc.Dropdown(options=[{"label": x, "value": x} for x in FACULTIES], value=FACULTIES, multi=True, id="f-faculty"),
                        ]),
                        html.Div([
                            html.Label("Residence", style={"fontWeight": "600", "fontSize": "13px", "display": "block", "marginBottom": "6px", "color": "#182b49"}),
                            dcc.Dropdown(options=[{"label": x, "value": x} for x in RESIDENCES], value=RESIDENCES, multi=True, id="f-residence"),
                        ]),
                        html.Div([
                            html.Label("Monthly Allowance", style={"fontWeight": "600", "fontSize": "13px", "display": "block", "marginBottom": "6px", "color": "#182b49"}),
                            dcc.Dropdown(options=[{"label": x, "value": x} for x in ALLOWANCES], value=ALLOWANCES, multi=True, id="f-allowance"),
                        ]),
                    ],
                ),
                html.Div(
                    style={"display": "grid", "gridTemplateColumns": "repeat(auto-fit, minmax(460px, 1fr))", "gap": "18px"},
                    children=[
                        question_card(
                            "RQ1 — Food Sources",
                            "Where do surveyed students primarily source their meals?",
                            "82.2% (37 of 45) buy from campus/local vendors vs. 35.6% (16 of 45) cafeteria and 11.1% (5 of 45) delivery.",
                            "fig-source",
                        ),
                        question_card(
                            "RQ2 — Weekly Food Spend",
                            "How much do students typically spend on food each week?",
                            "60.0% (27 of 45) spend under NGN 5,000/week, while 24.4% (11 of 45) spend NGN 5,000–10,000.",
                            "fig-spend",
                        ),
                        question_card(
                            "RQ3 — Allowance Share",
                            "What share of students' monthly allowance goes toward food?",
                            "77.8% (35 of 45) spend over 50% of monthly allowance on food, including 46.7% (21 of 45) over 70%.",
                            "fig-pct",
                        ),
                        question_card(
                            "RQ4 — Daily Meal Count",
                            "How many meals do surveyed students typically eat per day?",
                            "Students average 1.93 meals/day (64.4% eat 2 meals; 22.2% eat 1 meal), and 93.3% skipped a meal.",
                            "fig-meals",
                        ),
                        question_card(
                            "RQ5 — Allowance vs. Meal Skipping",
                            "Does meal skipping happen mainly among lower-allowance students or across all bands?",
                            "Meal skipping is 80%–100% across all allowance bands, showing time and access factors alongside cost.",
                            "fig-skip",
                            extra_style={"gridColumn": "1 / -1"},
                        ),
                    ],
                ),
                html.P(
                    "Privacy note: Only aggregated counts are embedded in this app; raw survey responses and CSV files are excluded from GitHub.",
                    style={"fontSize": "12px", "color": "#555e68", "marginTop": "18px"},
                ),
            ],
        ),
    ],
)


@app.callback(
    Output("kpi-n", "children"),
    Output("kpi-vendor", "children"),
    Output("kpi-high-pct", "children"),
    Output("kpi-skip", "children"),
    Output("fig-source", "figure"),
    Output("fig-spend", "figure"),
    Output("fig-pct", "figure"),
    Output("fig-meals", "figure"),
    Output("fig-skip", "figure"),
    Input("f-level", "value"),
    Input("f-faculty", "value"),
    Input("f-residence", "value"),
    Input("f-allowance", "value"),
)
def update_dashboard(levels, faculties, residences, allowances):
    levels = levels or LEVELS
    faculties = faculties or FACULTIES
    residences = residences or RESIDENCES
    allowances = allowances or ALLOWANCES

    sub = df[
        df["academic_level"].isin(levels)
        & df["faculty"].isin(faculties)
        & df["residence"].isin(residences)
        & df["monthly_allowance"].isin(allowances)
    ]
    total = int(sub["count"].sum())
    if total == 0:
        empty = style_fig(px.bar(title="No respondents match current filter selection"))
        return "0", "0.0%", "0.0%", "0.0%", empty, empty, empty, empty, empty

    v_cnt = int((sub["count"] * sub["uses_vendors"]).sum())
    c_cnt = int((sub["count"] * sub["uses_cafeteria"]).sum())
    d_cnt = int((sub["count"] * sub["uses_delivery"]).sum())
    high_cnt = int((sub["count"] * sub["food_allowance_pct"].isin(["51% --- 70%", "More than 70%"])).sum())
    skip_cnt = int((sub["count"] * (sub["skipped_meal"] == "Yes")).sum())

    src_df = pd.DataFrame({
        "Channel": ["Delivery", "University Cafeteria", "Campus / Local Vendors"],
        "Count": [d_cnt, c_cnt, v_cnt],
    })
    src_df["Pct"] = src_df["Count"] / total * 100
    fig_src = px.bar(
        src_df, x="Pct", y="Channel", orientation="h",
        text=src_df.apply(lambda r: f"{r['Pct']:.1f}% ({r['Count']})", axis=1),
        labels={"Pct": "Share (%)", "Channel": ""},
        title="Food Sourcing Channels",
        color="Channel",
        color_discrete_map={
            "Campus / Local Vendors": "#b85d19",
            "University Cafeteria": "#182b49",
            "Delivery": "#9aa5b1",
        },
    )
    fig_src.update_traces(textposition="outside", showlegend=False)
    fig_src.update_xaxes(range=[0, 105])
    style_fig(fig_src)

    sp_df = sub.groupby("weekly_food_spend", as_index=False)["count"].sum()
    sp_df["Pct"] = sp_df["count"] / total * 100
    sp_df["weekly_food_spend"] = pd.Categorical(sp_df["weekly_food_spend"], categories=SPEND_ORDER, ordered=True)
    sp_df = sp_df.sort_values("weekly_food_spend")
    fig_sp = px.bar(
        sp_df, x="weekly_food_spend", y="Pct",
        text=sp_df.apply(lambda r: f"{r['Pct']:.1f}% ({r['count']})", axis=1),
        labels={"weekly_food_spend": "Weekly Spend Band", "Pct": "Share (%)"},
        title="Weekly Food Spending",
        color_discrete_sequence=["#182b49"],
    )
    fig_sp.update_traces(textposition="outside")
    fig_sp.update_yaxes(range=[0, 80])
    style_fig(fig_sp)

    pct_df = sub.groupby("food_allowance_pct", as_index=False)["count"].sum()
    pct_df["Pct"] = pct_df["count"] / total * 100
    pct_df["food_allowance_pct"] = pd.Categorical(pct_df["food_allowance_pct"], categories=PCT_ORDER, ordered=True)
    pct_df = pct_df.sort_values("food_allowance_pct")
    fig_pct = px.bar(
        pct_df, x="food_allowance_pct", y="Pct",
        text=pct_df.apply(lambda r: f"{r['Pct']:.1f}% ({r['count']})", axis=1),
        labels={"food_allowance_pct": "Allowance Share", "Pct": "Share (%)"},
        title="Share of Monthly Allowance Spent on Food",
        color_discrete_sequence=["#6e3b1e"],
    )
    fig_pct.update_traces(textposition="outside")
    fig_pct.update_yaxes(range=[0, 65])
    style_fig(fig_pct)

    m_df = sub.groupby("meals_per_day", as_index=False)["count"].sum()
    m_df["Pct"] = m_df["count"] / total * 100
    m_df["meals_per_day"] = pd.Categorical(m_df["meals_per_day"], categories=MEAL_ORDER, ordered=True)
    m_df = m_df.sort_values("meals_per_day")
    fig_m = px.bar(
        m_df, x="meals_per_day", y="Pct",
        text=m_df.apply(lambda r: f"{r['Pct']:.1f}% ({r['count']})", axis=1),
        labels={"meals_per_day": "Meals Per Day", "Pct": "Share (%)"},
        title="Daily Meal Frequency",
        color_discrete_sequence=["#b85d19"],
    )
    fig_m.update_traces(textposition="outside")
    fig_m.update_yaxes(range=[0, 80])
    style_fig(fig_m)

    sk_grp = sub.groupby(["monthly_allowance", "skipped_meal"], as_index=False)["count"].sum()
    sk_tot = sub.groupby("monthly_allowance", as_index=False)["count"].sum().rename(columns={"count": "band_total"})
    sk_df = sk_grp[sk_grp["skipped_meal"] == "Yes"].merge(sk_tot, on="monthly_allowance")
    sk_df["SkipPct"] = sk_df["count"] / sk_df["band_total"] * 100
    sk_df["monthly_allowance"] = pd.Categorical(sk_df["monthly_allowance"], categories=ALLOWANCES, ordered=True)
    sk_df = sk_df.sort_values("monthly_allowance")
    fig_sk = px.bar(
        sk_df, x="monthly_allowance", y="SkipPct",
        text=sk_df.apply(lambda r: f"{r['SkipPct']:.0f}% ({r['count']}/{r['band_total']})", axis=1),
        labels={"monthly_allowance": "Monthly Allowance Band", "SkipPct": "Skipped Meal (%)"},
        title="Meal-Skipping Rate Across Monthly Allowance Bands",
        color_discrete_sequence=["#b85d19"],
    )
    fig_sk.update_traces(textposition="outside")
    fig_sk.update_yaxes(range=[0, 120])
    style_fig(fig_sk, height=340)

    return (
        f"{total} / 45",
        f"{v_cnt / total * 100:.1f}%",
        f"{high_cnt / total * 100:.1f}%",
        f"{skip_cnt / total * 100:.1f}%",
        fig_src, fig_sp, fig_pct, fig_m, fig_sk,
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8050)), debug=False)
