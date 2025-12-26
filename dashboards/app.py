import dash
from dash import dcc, html, dash_table
from dash.dependencies import Input, Output
import plotly.express as px
import pandas as pd
import os
from dotenv import load_dotenv
from backend.databricks.db_client import db_client

load_dotenv()

app = dash.Dash(__name__, external_stylesheets=[])

# Mock data for initial design if DB is empty
def get_metrics_data():
    query = "SELECT * FROM ps_copilot.ps_impact_metrics"
    data = db_client.execute_query(query)
    if not data:
        return pd.DataFrame([
            {"metric_date": "2023-01-01", "engagements_count": 5, "patterns_reused": 2, "est_hours_saved": 40.0, "top_industry": "Retail"},
            {"metric_date": "2023-02-01", "engagements_count": 8, "patterns_reused": 4, "est_hours_saved": 64.0, "top_industry": "FSI"}
        ])
    return pd.DataFrame(data)

app.layout = html.Div(style={'backgroundColor': '#0b0f19', 'color': '#f9fafb', 'padding': '2rem', 'fontFamily': 'Inter, sans-serif'}, children=[
    html.H1("PS Impact & Adoption Dashboard", style={'fontFamily': 'Outfit, sans-serif', 'marginBottom': '2rem'}),
    
    html.Div(className='row', style={'display': 'flex', 'gap': '2rem', 'marginBottom': '2rem'}, children=[
        html.Div(style={'flex': 1, 'backgroundColor': '#161b27', 'padding': '1.5rem', 'borderRadius': '12px', 'border': '1px solid #374151'}, children=[
            html.H3("Total Engagements", style={'fontSize': '1rem', 'color': '#9ca3af'}),
            html.H2(id='total-engagements', style={'fontSize': '2.5rem', 'margin': '0.5rem 0'})
        ]),
        html.Div(style={'flex': 1, 'backgroundColor': '#161b27', 'padding': '1.5rem', 'borderRadius': '12px', 'border': '1px solid #374151'}, children=[
            html.H3("Total Time Saved (Hours)", style={'fontSize': '1rem', 'color': '#9ca3af'}),
            html.H2(id='total-time-saved', style={'fontSize': '2.5rem', 'margin': '0.5rem 0', 'color': '#10b981'})
        ]),
        html.Div(style={'flex': 1, 'backgroundColor': '#161b27', 'padding': '1.5rem', 'borderRadius': '12px', 'border': '1px solid #374151'}, children=[
            html.H3("Pattern Reuse Rate", style={'fontSize': '1rem', 'color': '#9ca3af'}),
            html.H2(id='reuse-rate', style={'fontSize': '2.5rem', 'margin': '0.5rem 0', 'color': '#ff3621'})
        ]),
    ]),

    html.Div(className='row', style={'display': 'flex', 'gap': '2rem'}, children=[
        html.Div(style={'flex': 1, 'backgroundColor': '#161b27', 'padding': '1.5rem', 'borderRadius': '12px', 'border': '1px solid #374151'}, children=[
            dcc.Graph(id='engagement-trend')
        ]),
        html.Div(style={'flex': 1, 'backgroundColor': '#161b27', 'padding': '1.5rem', 'borderRadius': '12px', 'border': '1px solid #374151'}, children=[
            dcc.Graph(id='industry-split')
        ]),
    ])
])

@app.callback(
    [Output('total-engagements', 'children'),
     Output('total-time-saved', 'children'),
     Output('reuse-rate', 'children'),
     Output('engagement-trend', 'figure'),
     Output('industry-split', 'figure')],
    [Input('engagement-trend', 'id')]
)
def update_dashboard(_):
    df = get_metrics_data()
    
    total_e = df['engagements_count'].sum()
    total_s = df['est_hours_saved'].sum()
    reuse = f"{(df['patterns_reused'].sum() / total_e * 100):.1f}%" if total_e > 0 else "0%"
    
    fig_trend = px.line(df, x='metric_date', y='engagements_count', title='Engagements Over Time', template='plotly_dark')
    fig_trend.update_layout(plot_bgcolor='#161b27', paper_bgcolor='#161b27')
    
    fig_industry = px.pie(df, names='top_industry', values='engagements_count', title='Top Industries', template='plotly_dark')
    fig_industry.update_layout(plot_bgcolor='#161b27', paper_bgcolor='#161b27')
    
    return str(total_e), f"{total_s:,.0f}", reuse, fig_trend, fig_industry

if __name__ == '__main__':
    app.run_server(debug=True, port=8050)
