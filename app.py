server = app.server
"""
Group 6 Student Food Spending & Cafeteria Use Dashboard (SEN 381 Data Science Projects).

Uses aggregated categorical counts (no raw respondent rows, timestamps, or CSV files on GitHub)
while still supporting interactive filtering by academic level, faculty, residence, and allowance.

Run locally:   python app.py          then open http://127.0.0.1:8050
Run on Render: gunicorn app:server
"""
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
        html.Div(id=kpi_id, className="kpi-value"),
        html.Div(label, className="kpi-label"),
    ], className="kpi")


def question_card(code, question, finding, graph_id):
    return html.Div([
        html.Div(code, className="q-code"),
        html.H3(question),
        html.P(finding, className="finding"),
        dcc.Graph(id=graph_id, config={"displaylogo": False}),
    ], className="card")


app = Dash(__name__, title="Group 6 | Student Food Spending & Cafeteria Use")
server = app.server

app.index_string = """<!DOCTYPE html><html><head>{%metas%}<title>{%title%}</title>{%favicon%}{%css%}
<style>
body{margin:0;background:#faf6f0;font-family:'Segoe UI',Arial,sans-serif;color:#1e242b}
.header{background:#182b49;color:#fff;padding:22px 32px;border-bottom:4px solid #b85d19}
.header h1{margin:0;font-size:26px}.header p{margin:6px 0 0;color:#e6dcce;font-size:14px}
.wrap{max-width:1240px;margin:0 auto;padding:20px}
.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-bottom:18px}
.kpi{background:#fff;border-radius:10px;padding:16px;
