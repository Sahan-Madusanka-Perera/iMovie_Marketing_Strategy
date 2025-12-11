"""
IMovie Interactive Dashboard - Complete Analytics & Marketing Strategy
Professional Interactive Dashboard with Data Analysis + December 2025 Marketing Strategy

Purpose: Comprehensive data exploration and marketing strategy visualization
Data Period: UP TO November 2025 (planning for December 2025)
Run: python dashboard.py
Access: http://127.0.0.1:8050/
"""

import dash
from dash import dcc, html, Input, Output
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np

# Initialize Dash application
app = dash.Dash(
    __name__, 
    meta_tags=[{"name": "viewport", "content": "width=device-width, initial-scale=1"}]
)
app.title = "IMovie Analytics Dashboard"

server = app.server  # For deployment

# Load and prepare data
try:
    df = pd.read_csv('Film_Dataset.csv')
    df['Release_Date'] = pd.to_datetime(df['Release_Date'], errors='coerce')
    df['Viewer_Rate'] = pd.to_numeric(df['Viewer_Rate'], errors='coerce')
    df['Viewing_Month_Date'] = pd.to_datetime(df['Viewing_Month'], format='%Y-%m', errors='coerce')
    df['Month_Name'] = df['Viewing_Month_Date'].dt.strftime('%B')
    df['Month_Num'] = df['Viewing_Month_Date'].dt.month
    df['Year'] = df['Viewing_Month_Date'].dt.year
    
    # CRITICAL: Exclude December 2025 data (we're planning for it)
    cutoff_date = pd.to_datetime('2025-11-30')
    df = df[df['Viewing_Month_Date'] <= cutoff_date].copy()
    
    # Get historical December data
    historical_december = df[df['Month_Num'] == 12].copy()
    
    print(f"\nDashboard Data Period: {df['Viewing_Month_Date'].min()} to {df['Viewing_Month_Date'].max()}")
    print(f"Total records loaded: {len(df)}")
    print(f"Historical December records: {len(historical_december)}")
    
except FileNotFoundError:
    print("ERROR: Film_Dataset.csv not found. Please ensure the file is in the current directory.")
    exit(1)

# Professional color scheme
COLORS = {
    'primary': '#1f77b4',
    'secondary': '#ff7f0e',
    'success': '#2ca02c',
    'danger': '#d62728',
    'background': '#f8f9fa',
    'card': '#ffffff',
    'text': '#2c3e50',
    'border': '#bdc3c7'
}

# Calculate KPIs
total_films = len(df)
total_views = df['Number_of_Views'].sum()
avg_rating = df['Viewer_Rate'].mean()
top_category = df.groupby('Category')['Number_of_Views'].sum().idxmax()

# December projections
if len(historical_december) > 0:
    dec_avg_views = historical_december['Number_of_Views'].mean()
    dec_target_views = dec_avg_views * 1.15
    dec_total_target = historical_december['Number_of_Views'].sum() * 1.15
    dec_target_text = f"Dec 2025 Target: {dec_target_views:,.0f} avg views/film"
else:
    dec_target_views = 0
    dec_total_target = 0
    dec_target_text = "Insufficient December data"

# Application layout
app.layout = html.Div([
    # Header
    html.Div([
        html.Div([
            html.H1("IMovie Analytics Dashboard", 
                   style={
                       'color': 'white', 
                       'margin': '0', 
                       'fontSize': '2.5rem',
                       'fontWeight': '700'
                   }),
            html.P("Complete Data Analysis & December 2025 Marketing Strategy", 
                  style={
                      'color': '#e0e0e0', 
                      'margin': '5px 0 0 0', 
                      'fontSize': '1.1rem',
                      'fontWeight': '300'
                  })
        ], style={'flex': '1'}),
    ], style={
        'background': 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
        'padding': '30px 40px',
        'marginBottom': '25px',
        'boxShadow': '0 4px 12px rgba(0,0,0,0.15)',
        'display': 'flex',
        'alignItems': 'center'
    }),
    
    # Data Period Notice
    html.Div([
        html.Div([
            html.Strong("Data Analysis Period: ", style={'color': COLORS['danger']}),
            html.Span(f"Up to November 2025 (Planning for December 2025)", 
                     style={'color': COLORS['text']}),
            html.Span(f" | {dec_target_text}", 
                     style={'marginLeft': '20px', 'color': COLORS['success'], 'fontWeight': 'bold'})
        ])
    ], style={
        'background': '#fff3cd',
        'padding': '12px 40px',
        'marginBottom': '25px',
        'border': '2px solid #ffc107',
        'borderRadius': '8px',
        'marginLeft': '30px',
        'marginRight': '30px',
        'textAlign': 'center',
        'fontSize': '0.95rem'
    }),
    
    # Main Tabs
    dcc.Tabs(id='main-tabs', value='data-analysis', children=[
        # TAB 1: DATA ANALYSIS
        dcc.Tab(label='Data Analysis', value='data-analysis', style={'padding': '10px', 'fontWeight': 'bold'},
                selected_style={'padding': '10px', 'fontWeight': 'bold', 'borderTop': '3px solid #667eea'},
                children=[
            html.Div([
                # KPI Cards Row
                html.Div([
                    # Total Films Card
                    html.Div([
                        html.Div([
                            html.H4("Total Films", 
                                   style={'color': '#7f8c8d', 'margin': '0 0 10px 0', 'fontSize': '0.9rem', 'fontWeight': '600'}),
                            html.H2(f"{total_films:,}", 
                                   style={'color': COLORS['primary'], 'margin': '0', 'fontSize': '2.5rem', 'fontWeight': '700'}),
                            html.P("Content Library", 
                                  style={'color': '#95a5a6', 'margin': '10px 0 0 0', 'fontSize': '0.85rem'})
                        ], style={'padding': '25px'})
                    ], style={
                        'background': 'white',
                        'borderRadius': '12px',
                        'boxShadow': '0 2px 8px rgba(0,0,0,0.08)',
                        'flex': '1',
                        'margin': '0 12px',
                        'minWidth': '200px',
                        'border': f'1px solid {COLORS["border"]}'
                    }),
                    
                    html.Div([
                        html.Div([
                            html.H4("Total Views", 
                                   style={'color': '#7f8c8d', 'margin': '0 0 10px 0', 'fontSize': '0.9rem', 'fontWeight': '600'}),
                            html.H2(f"{total_views:,}", 
                                   style={'color': COLORS['success'], 'margin': '0', 'fontSize': '2.5rem', 'fontWeight': '700'}),
                            html.P("Platform Engagement", 
                                  style={'color': '#95a5a6', 'margin': '10px 0 0 0', 'fontSize': '0.85rem'})
                        ], style={'padding': '25px'})
                    ], style={
                        'background': 'white',
                        'borderRadius': '12px',
                        'boxShadow': '0 2px 8px rgba(0,0,0,0.08)',
                        'flex': '1',
                        'margin': '0 12px',
                        'minWidth': '200px',
                        'border': f'1px solid {COLORS["border"]}'
                    }),
                    
                    html.Div([
                        html.Div([
                            html.H4("Average Rating", 
                                   style={'color': '#7f8c8d', 'margin': '0 0 10px 0', 'fontSize': '0.9rem', 'fontWeight': '600'}),
                            html.H2(f"{avg_rating:.2f}/10", 
                                   style={'color': COLORS['secondary'], 'margin': '0', 'fontSize': '2.5rem', 'fontWeight': '700'}),
                            html.P("Quality Score", 
                                  style={'color': '#95a5a6', 'margin': '10px 0 0 0', 'fontSize': '0.85rem'})
                        ], style={'padding': '25px'})
                    ], style={
                        'background': 'white',
                        'borderRadius': '12px',
                        'boxShadow': '0 2px 8px rgba(0,0,0,0.08)',
                        'flex': '1',
                        'margin': '0 12px',
                        'minWidth': '200px',
                        'border': f'1px solid {COLORS["border"]}'
                    }),
                    
                    html.Div([
                        html.Div([
                            html.H4("Top Category", 
                                   style={'color': '#7f8c8d', 'margin': '0 0 10px 0', 'fontSize': '0.9rem', 'fontWeight': '600'}),
                            html.H2(top_category, 
                                   style={'color': COLORS['danger'], 'margin': '0', 'fontSize': '1.8rem', 'fontWeight': '700'}),
                            html.P("Most Viewed", 
                                  style={'color': '#95a5a6', 'margin': '10px 0 0 0', 'fontSize': '0.85rem'})
                        ], style={'padding': '25px'})
                    ], style={
                        'background': 'white',
                        'borderRadius': '12px',
                        'boxShadow': '0 2px 8px rgba(0,0,0,0.08)',
                        'flex': '1',
                        'margin': '0 12px',
                        'minWidth': '200px',
                        'border': f'1px solid {COLORS["border"]}'
                    }),
                ], style={
                    'display': 'flex',
                    'flexWrap': 'wrap',
                    'padding': '20px 30px',
                    'marginBottom': '20px'
                }),
                
                # Filters Section
                html.Div([
                    html.H3("Data Filters", 
                           style={'margin': '0 0 20px 0', 'color': COLORS['text'], 'fontSize': '1.3rem', 'fontWeight': '600'}),
                    
                    html.Div([
                        html.Div([
                            html.Label("Category Filter:", 
                                      style={'fontWeight': '600', 'marginBottom': '8px', 'display': 'block', 'color': COLORS['text']}),
                            dcc.Dropdown(
                                id='category-filter',
                                options=[{'label': 'All Categories', 'value': 'all'}] + 
                                        [{'label': cat, 'value': cat} for cat in sorted(df['Category'].unique())],
                                value='all',
                                style={'width': '100%'},
                                clearable=False
                            )
                        ], style={'flex': '1', 'margin': '0 10px'}),
                        
                        html.Div([
                            html.Label("Language Filter:", 
                                      style={'fontWeight': '600', 'marginBottom': '8px', 'display': 'block', 'color': COLORS['text']}),
                            dcc.Dropdown(
                                id='language-filter',
                                options=[{'label': 'All Languages', 'value': 'all'}] + 
                                        [{'label': lang, 'value': lang} for lang in sorted(df['Language'].unique())],
                                value='all',
                                style={'width': '100%'},
                                clearable=False
                            )
                        ], style={'flex': '1', 'margin': '0 10px'}),
                        
                        html.Div([
                            html.Label("Rating Range:", 
                                      style={'fontWeight': '600', 'marginBottom': '8px', 'display': 'block', 'color': COLORS['text']}),
                            dcc.RangeSlider(
                                id='rating-filter',
                                min=df['Viewer_Rate'].min(),
                                max=df['Viewer_Rate'].max(),
                                step=0.5,
                                value=[df['Viewer_Rate'].min(), df['Viewer_Rate'].max()],
                                marks={i: {'label': str(i), 'style': {'fontSize': '0.85rem'}} 
                                       for i in range(int(df['Viewer_Rate'].min()), int(df['Viewer_Rate'].max())+1)},
                                tooltip={"placement": "bottom", "always_visible": True}
                            )
                        ], style={'flex': '2', 'margin': '0 10px'}),
                    ], style={'display': 'flex', 'flexWrap': 'wrap', 'alignItems': 'flex-end'}),
                ], style={
                    'background': 'white',
                    'padding': '25px',
                    'marginBottom': '25px',
                    'borderRadius': '12px',
                    'boxShadow': '0 2px 8px rgba(0,0,0,0.08)',
                    'marginLeft': '30px',
                    'marginRight': '30px',
                    'border': f'1px solid {COLORS["border"]}'
                }),
                
                # Charts
                html.Div([
                    html.Div([
                        dcc.Graph(id='category-performance-chart', config={'displayModeBar': False})
                    ], style={'flex': '1', 'margin': '0 12px'}),
                    
                    html.Div([
                        dcc.Graph(id='language-distribution-chart', config={'displayModeBar': False})
                    ], style={'flex': '1', 'margin': '0 12px'}),
                ], style={'display': 'flex', 'flexWrap': 'wrap', 'padding': '0 30px', 'marginBottom': '25px'}),
                
                html.Div([
                    html.Div([
                        dcc.Graph(id='monthly-trend-chart', config={'displayModeBar': False})
                    ], style={'flex': '2', 'margin': '0 12px'}),
                    
                    html.Div([
                        dcc.Graph(id='rating-distribution-chart', config={'displayModeBar': False})
                    ], style={'flex': '1', 'margin': '0 12px'}),
                ], style={'display': 'flex', 'flexWrap': 'wrap', 'padding': '0 30px', 'marginBottom': '25px'}),
                
                html.Div([
                    html.Div([
                        dcc.Graph(id='scatter-plot', config={'displayModeBar': False})
                    ], style={'flex': '1', 'margin': '0 12px'}),
                    
                    html.Div([
                        dcc.Graph(id='top-films-chart', config={'displayModeBar': False})
                    ], style={'flex': '1', 'margin': '0 12px'}),
                ], style={'display': 'flex', 'flexWrap': 'wrap', 'padding': '0 30px', 'marginBottom': '30px'}),
            ])
        ]),
        
        # TAB 2: DECEMBER 2025 MARKETING STRATEGY
        dcc.Tab(label='December 2025 Strategy', value='december-strategy', style={'padding': '10px', 'fontWeight': 'bold'},
                selected_style={'padding': '10px', 'fontWeight': 'bold', 'borderTop': '3px solid #e74c3c'},
                children=[
            html.Div([
                # December Strategy KPIs
                html.Div([
                    html.H2("December 2025 Marketing Targets", 
                           style={'textAlign': 'center', 'color': COLORS['text'], 'marginBottom': '30px', 'marginTop': '20px'}),
                    
                    html.Div([
                        html.Div([
                            html.Div([
                                html.H4("Target Total Views", style={'color': '#7f8c8d', 'margin': '0 0 10px 0', 'fontSize': '0.9rem'}),
                                html.H2(f"{dec_total_target:,.0f}", style={'color': '#3498db', 'margin': '0', 'fontSize': '2.5rem', 'fontWeight': '700'}),
                                html.P(f"Baseline: {historical_december['Number_of_Views'].sum():,.0f}", style={'color': '#95a5a6', 'margin': '10px 0 0 0', 'fontSize': '0.85rem', 'fontStyle': 'italic'})
                            ], style={'padding': '25px'})
                        ], style={'background': 'white', 'borderRadius': '12px', 'boxShadow': '0 2px 8px rgba(0,0,0,0.08)', 'flex': '1', 'margin': '0 12px', 'border': '2px solid #3498db'}),
                        
                        html.Div([
                            html.Div([
                                html.H4("Avg Views/Film", style={'color': '#7f8c8d', 'margin': '0 0 10px 0', 'fontSize': '0.9rem'}),
                                html.H2(f"{dec_target_views:,.0f}", style={'color': '#2ecc71', 'margin': '0', 'fontSize': '2.5rem', 'fontWeight': '700'}),
                                html.P(f"Baseline: {dec_avg_views:,.0f}", style={'color': '#95a5a6', 'margin': '10px 0 0 0', 'fontSize': '0.85rem', 'fontStyle': 'italic'})
                            ], style={'padding': '25px'})
                        ], style={'background': 'white', 'borderRadius': '12px', 'boxShadow': '0 2px 8px rgba(0,0,0,0.08)', 'flex': '1', 'margin': '0 12px', 'border': '2px solid #2ecc71'}),
                        
                        html.Div([
                            html.Div([
                                html.H4("Target Rating", style={'color': '#7f8c8d', 'margin': '0 0 10px 0', 'fontSize': '0.9rem'}),
                                html.H2("4.2/10", style={'color': '#f39c12', 'margin': '0', 'fontSize': '2.5rem', 'fontWeight': '700'}),
                                html.P("Quality Threshold", style={'color': '#95a5a6', 'margin': '10px 0 0 0', 'fontSize': '0.85rem'})
                            ], style={'padding': '25px'})
                        ], style={'background': 'white', 'borderRadius': '12px', 'boxShadow': '0 2px 8px rgba(0,0,0,0.08)', 'flex': '1', 'margin': '0 12px', 'border': '2px solid #f39c12'}),
                        
                        html.Div([
                            html.Div([
                                html.H4("New Subscribers", style={'color': '#7f8c8d', 'margin': '0 0 10px 0', 'fontSize': '0.9rem'}),
                                html.H2("+20%", style={'color': '#e74c3c', 'margin': '0', 'fontSize': '2.5rem', 'fontWeight': '700'}),
                                html.P("vs November 2025", style={'color': '#95a5a6', 'margin': '10px 0 0 0', 'fontSize': '0.85rem'})
                            ], style={'padding': '25px'})
                        ], style={'background': 'white', 'borderRadius': '12px', 'boxShadow': '0 2px 8px rgba(0,0,0,0.08)', 'flex': '1', 'margin': '0 12px', 'border': '2px solid #e74c3c'}),
                    ], style={'display': 'flex', 'flexWrap': 'wrap', 'padding': '0 30px', 'marginBottom': '30px'}),
                ]),
                
                # Strategy Charts Row 1
                html.Div([
                    html.Div([
                        dcc.Graph(id='campaign-timeline-chart', config={'displayModeBar': False})
                    ], style={'flex': '1', 'margin': '0 12px'}),
                    
                    html.Div([
                        dcc.Graph(id='budget-allocation-chart', config={'displayModeBar': False})
                    ], style={'flex': '1', 'margin': '0 12px'}),
                ], style={'display': 'flex', 'flexWrap': 'wrap', 'padding': '0 30px', 'marginBottom': '25px'}),
                
                # Strategy Charts Row 2
                html.Div([
                    html.Div([
                        dcc.Graph(id='content-schedule-chart', config={'displayModeBar': False})
                    ], style={'flex': '1', 'margin': '0 12px'}),
                    
                    html.Div([
                        dcc.Graph(id='target-audience-chart', config={'displayModeBar': False})
                    ], style={'flex': '1', 'margin': '0 12px'}),
                ], style={'display': 'flex', 'flexWrap': 'wrap', 'padding': '0 30px', 'marginBottom': '25px'}),
                
                # Strategy Charts Row 3
                html.Div([
                    html.Div([
                        dcc.Graph(id='december-comparison-chart', config={'displayModeBar': False})
                    ], style={'flex': '1', 'margin': '0 12px'}),
                ], style={'display': 'flex', 'flexWrap': 'wrap', 'padding': '0 30px', 'marginBottom': '30px'}),
            ])
        ]),
    ], style={'marginLeft': '30px', 'marginRight': '30px'}),
    
    # Footer
    html.Div([
        html.P([
            html.Span("IMovie Analytics Dashboard | Big Data Analysis Module | December 2025", style={'marginRight': '20px'}),
            html.Span("Data Period: Up to November 2025", style={'color': COLORS['danger'], 'fontWeight': 'bold'})
        ], style={
            'margin': '0', 
            'color': '#7f8c8d', 
            'textAlign': 'center',
            'fontSize': '0.9rem'
        })
    ], style={
        'padding': '25px',
        'background': COLORS['background'],
        'marginTop': '30px',
        'borderTop': f'1px solid {COLORS["border"]}'
    })
    
], style={
    'background': COLORS['background'], 
    'minHeight': '100vh', 
    'fontFamily': '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif'
})


# Callbacks for Data Analysis Tab
@app.callback(
    [Output('category-performance-chart', 'figure'),
     Output('language-distribution-chart', 'figure'),
     Output('monthly-trend-chart', 'figure'),
     Output('rating-distribution-chart', 'figure'),
     Output('scatter-plot', 'figure'),
     Output('top-films-chart', 'figure')],
    [Input('category-filter', 'value'),
     Input('language-filter', 'value'),
     Input('rating-filter', 'value')]
)
def update_data_analysis_charts(selected_category, selected_language, rating_range):
    """Update data analysis charts based on filters."""
    filtered_df = df.copy()
    
    if selected_category != 'all':
        filtered_df = filtered_df[filtered_df['Category'] == selected_category]
    
    if selected_language != 'all':
        filtered_df = filtered_df[filtered_df['Language'] == selected_language]
    
    filtered_df = filtered_df[
        (filtered_df['Viewer_Rate'] >= rating_range[0]) & 
        (filtered_df['Viewer_Rate'] <= rating_range[1])
    ]
    
    # Chart 1: Category Performance
    category_views = filtered_df.groupby('Category')['Number_of_Views'].sum().sort_values(ascending=True)
    fig1 = go.Figure(go.Bar(
        x=category_views.values, y=category_views.index, orientation='h',
        marker=dict(color=category_views.values, colorscale='Blues', line=dict(color='#34495e', width=1)),
        text=[f'{v:,}' for v in category_views.values], textposition='auto',
        hovertemplate='<b>%{y}</b><br>Views: %{x:,}<extra></extra>'
    ))
    fig1.update_layout(
        title={'text': "Category Performance (Total Views)", 'font': {'size': 16, 'color': COLORS['text']}},
        xaxis_title="Total Views", yaxis_title="Category", template="plotly_white",
        height=400, margin=dict(l=20, r=20, t=60, b=20), paper_bgcolor='white', plot_bgcolor='white'
    )
    
    # Chart 2: Language Distribution
    language_data = filtered_df['Language'].value_counts()
    fig2 = go.Figure(go.Pie(
        labels=language_data.index, values=language_data.values, hole=0.4,
        marker=dict(colors=px.colors.qualitative.Set3, line=dict(color='white', width=2)),
        textinfo='label+percent', hovertemplate='<b>%{label}</b><br>Films: %{value}<br>%{percent}<extra></extra>'
    ))
    fig2.update_layout(
        title={'text': "Content Distribution by Language", 'font': {'size': 16, 'color': COLORS['text']}},
        template="plotly_white", height=400, margin=dict(l=20, r=20, t=60, b=20), paper_bgcolor='white'
    )
    
    # Chart 3: Monthly Trend
    month_order = ['January', 'February', 'March', 'April', 'May', 'June',
                  'July', 'August', 'September', 'October', 'November', 'December']
    monthly_views = filtered_df.groupby('Month_Name')['Number_of_Views'].sum()
    monthly_views = monthly_views.reindex([m for m in month_order if m in monthly_views.index], fill_value=0)
    
    fig3 = go.Figure()
    fig3.add_trace(go.Scatter(
        x=monthly_views.index, y=monthly_views.values, mode='lines+markers', fill='tonexty',
        line=dict(color='#667eea', width=3), marker=dict(size=10, color='#764ba2', line=dict(color='white', width=2)),
        name='Views', hovertemplate='<b>%{x}</b><br>Views: %{y:,}<extra></extra>'
    ))
    
    if 'December' in monthly_views.index:
        dec_idx = list(monthly_views.index).index('December')
        fig3.add_trace(go.Scatter(
            x=['December'], y=[monthly_views.iloc[dec_idx]], mode='markers',
            marker=dict(size=15, color='red', line=dict(color='white', width=2)),
            name='December (Historical)', hovertemplate='<b>December (Historical)</b><br>Views: %{y:,}<extra></extra>'
        ))
    
    fig3.update_layout(
        title={'text': "Monthly Viewing Trends (Data up to Nov 2025)", 'font': {'size': 16, 'color': COLORS['text']}},
        xaxis_title="Month", yaxis_title="Total Views", template="plotly_white",
        height=400, margin=dict(l=20, r=20, t=60, b=20), paper_bgcolor='white', plot_bgcolor='white', showlegend=True
    )
    
    # Chart 4: Rating Distribution
    fig4 = go.Figure(go.Histogram(
        x=filtered_df['Viewer_Rate'], nbinsx=20,
        marker=dict(color='#ff7f0e', line=dict(color='white', width=1)),
        hovertemplate='Rating: %{x}<br>Count: %{y}<extra></extra>'
    ))
    mean_rating = filtered_df['Viewer_Rate'].mean()
    fig4.add_vline(x=mean_rating, line_dash="dash", line_color="red", line_width=2,
                   annotation_text=f"Mean: {mean_rating:.2f}", annotation_position="top")
    fig4.add_vline(x=4.2, line_dash="dot", line_color="green", line_width=2,
                   annotation_text="Dec 2025 Target: 4.2", annotation_position="bottom")
    fig4.update_layout(
        title={'text': "Rating Distribution", 'font': {'size': 16, 'color': COLORS['text']}},
        xaxis_title="Viewer Rating", yaxis_title="Frequency", template="plotly_white",
        height=400, margin=dict(l=20, r=20, t=60, b=20), paper_bgcolor='white', plot_bgcolor='white'
    )
    
    # Chart 5: Scatter Plot
    fig5 = go.Figure(go.Scatter(
        x=filtered_df['Viewer_Rate'], y=filtered_df['Number_of_Views'], mode='markers',
        marker=dict(size=8, color=filtered_df['Number_of_Views'], colorscale='Viridis',
                   showscale=True, colorbar=dict(title="Views"), line=dict(color='white', width=0.5)),
        text=filtered_df['Film_Name'], hovertemplate='<b>%{text}</b><br>Rating: %{x}<br>Views: %{y:,}<extra></extra>'
    ))
    
    if len(filtered_df) > 1:
        correlation = filtered_df['Viewer_Rate'].corr(filtered_df['Number_of_Views'])
        fig5.add_annotation(x=0.05, y=0.95, xref='paper', yref='paper', text=f'Correlation: {correlation:.3f}',
                           showarrow=False, bgcolor='rgba(255,255,255,0.9)', bordercolor='black', borderwidth=1)
    
    fig5.update_layout(
        title={'text': "Rating vs Views Analysis", 'font': {'size': 16, 'color': COLORS['text']}},
        xaxis_title="Viewer Rating", yaxis_title="Number of Views", template="plotly_white",
        height=400, margin=dict(l=20, r=20, t=60, b=20), paper_bgcolor='white', plot_bgcolor='white'
    )
    
    # Chart 6: Top Films
    top_films = filtered_df.nlargest(10, 'Number_of_Views')
    fig6 = go.Figure(go.Bar(
        x=top_films['Number_of_Views'], y=top_films['Film_Name'], orientation='h',
        marker=dict(color='#2ca02c', line=dict(color='#27ae60', width=1)),
        text=[f'{v:,}' for v in top_films['Number_of_Views']], textposition='auto',
        hovertemplate='<b>%{y}</b><br>Views: %{x:,}<extra></extra>'
    ))
    fig6.update_layout(
        title={'text': "Top 10 Most Viewed Films", 'font': {'size': 16, 'color': COLORS['text']}},
        xaxis_title="Views", yaxis_title="", template="plotly_white",
        height=400, margin=dict(l=20, r=20, t=60, b=20), paper_bgcolor='white', plot_bgcolor='white'
    )
    
    return fig1, fig2, fig3, fig4, fig5, fig6


# Callbacks for December Strategy Tab
@app.callback(
    [Output('campaign-timeline-chart', 'figure'),
     Output('budget-allocation-chart', 'figure'),
     Output('content-schedule-chart', 'figure'),
     Output('target-audience-chart', 'figure'),
     Output('december-comparison-chart', 'figure')],
    [Input('main-tabs', 'value')]
)
def update_strategy_charts(tab):
    """Update December 2025 strategy charts."""
    
    # Campaign Timeline
    weeks = ['Week 1\n(Dec 1-7)', 'Week 2\n(Dec 8-14)', 'Week 3\n(Dec 15-21)', 'Week 4\n(Dec 22-28)', 'Week 5\n(Dec 29-31)']
    budget_pct = [30, 25, 25, 15, 5]
    colors_timeline = ['#e74c3c', '#3498db', '#2ecc71', '#f39c12', '#9b59b6']
    
    fig_timeline = go.Figure()
    fig_timeline.add_trace(go.Bar(
        x=weeks, y=budget_pct,
        marker=dict(color=colors_timeline, line=dict(color='black', width=2)),
        text=[f'{p}%' for p in budget_pct], textposition='auto', textfont=dict(size=14, color='white'),
        hovertemplate='<b>%{x}</b><br>Budget: %{y}%<extra></extra>'
    ))
    fig_timeline.update_layout(
        title={'text': "Campaign Timeline & Budget by Week", 'font': {'size': 16, 'color': COLORS['text']}},
        xaxis_title="Campaign Week", yaxis_title="Budget Allocation (%)", template="plotly_white",
        height=400, margin=dict(l=20, r=20, t=60, b=20), paper_bgcolor='white', plot_bgcolor='white'
    )
    
    # Budget Allocation by Category
    if len(historical_december) > 0:
        category_budget = historical_december.groupby('Category')['Number_of_Views'].sum()
        category_budget_pct = (category_budget / category_budget.sum() * 100).round(1)
    else:
        category_budget_pct = pd.Series({'Action/Sci-Fi': 30, 'Romance': 25, 'Comedy': 20, 'Drama/Thriller': 15, 'Other': 10})
    
    fig_budget = go.Figure(go.Pie(
        labels=category_budget_pct.index, values=category_budget_pct.values,
        marker=dict(colors=px.colors.qualitative.Set3, line=dict(color='white', width=2)),
        textinfo='label+percent', textfont=dict(size=12),
        hovertemplate='<b>%{label}</b><br>Budget: %{value:.1f}%<extra></extra>'
    ))
    fig_budget.update_layout(
        title={'text': "Marketing Budget Allocation by Category", 'font': {'size': 16, 'color': COLORS['text']}},
        template="plotly_white", height=400, margin=dict(l=20, r=20, t=60, b=20), paper_bgcolor='white'
    )
    
    # Content Release Schedule
    release_days = [1, 5, 8, 12, 15, 19, 22, 26, 29]
    release_counts = [4, 3, 2, 3, 5, 2, 3, 2, 2]
    priority_colors = ['#e74c3c', '#e74c3c', '#f39c12', '#f39c12', '#e74c3c', '#3498db', '#f39c12', '#3498db', '#3498db']
    
    fig_schedule = go.Figure()
    fig_schedule.add_trace(go.Scatter(
        x=[f'Dec {d}' for d in release_days], y=release_counts, mode='markers+lines',
        marker=dict(size=15, color=priority_colors, line=dict(color='black', width=2)),
        line=dict(color='gray', width=2, dash='dash'),
        text=[f'{c} films' for c in release_counts], textposition='top center',
        hovertemplate='<b>%{x}</b><br>Releases: %{y} films<extra></extra>'
    ))
    fig_schedule.update_layout(
        title={'text': "Content Release Schedule", 'font': {'size': 16, 'color': COLORS['text']}},
        xaxis_title="Release Date", yaxis_title="Number of Films", template="plotly_white",
        height=400, margin=dict(l=20, r=20, t=60, b=20), paper_bgcolor='white', plot_bgcolor='white'
    )
    
    # Target Audience Strategy
    if len(historical_december) > 0:
        language_targets = historical_december.groupby('Language')['Number_of_Views'].sum().nlargest(5)
    else:
        language_targets = pd.Series({'Hindi': 40, 'Tamil': 25, 'English': 15, 'Malayalam': 12, 'Other': 8})
    
    fig_audience = go.Figure(go.Bar(
        x=language_targets.values, y=language_targets.index, orientation='h',
        marker=dict(color='steelblue', line=dict(color='black', width=1.5)),
        text=[f'{v:,.0f}' for v in language_targets.values], textposition='auto',
        hovertemplate='<b>%{y}</b><br>Target Views: %{x:,}<extra></extra>'
    ))
    fig_audience.update_layout(
        title={'text': "Target Audience by Language Market", 'font': {'size': 16, 'color': COLORS['text']}},
        xaxis_title="Target Views", yaxis_title="Language", template="plotly_white",
        height=400, margin=dict(l=20, r=20, t=60, b=20), paper_bgcolor='white', plot_bgcolor='white'
    )
    
    # December Historical vs Target Comparison
    if len(historical_december) > 0:
        yearly_dec = historical_december.groupby('Year')['Number_of_Views'].sum()
        years = list(yearly_dec.index) + [2025]
        values = list(yearly_dec.values) + [dec_total_target]
    else:
        years = [2020, 2021, 2022, 2023, 2024, 2025]
        values = [800000, 900000, 950000, 1000000, 1100000, 1265000]
    
    colors_comparison = ['steelblue'] * (len(years) - 1) + ['#e74c3c']
    
    fig_comparison = go.Figure()
    fig_comparison.add_trace(go.Bar(
        x=[str(int(y)) for y in years], y=values,
        marker=dict(color=colors_comparison, line=dict(color='black', width=2)),
        text=[f'{v:,.0f}' for v in values], textposition='auto',
        hovertemplate='<b>December %{x}</b><br>Views: %{y:,}<extra></extra>'
    ))
    fig_comparison.add_annotation(
        x=len(years)-1, y=values[-1],
        text="2025 TARGET", showarrow=True, arrowhead=2, arrowcolor='red',
        ax=0, ay=-40, font=dict(size=12, color='red', family='Arial Black')
    )
    fig_comparison.update_layout(
        title={'text': "December Performance: Historical vs 2025 Target", 'font': {'size': 16, 'color': COLORS['text']}},
        xaxis_title="Year", yaxis_title="Total Views", template="plotly_white",
        height=400, margin=dict(l=20, r=20, t=60, b=20), paper_bgcolor='white', plot_bgcolor='white'
    )
    
    return fig_timeline, fig_budget, fig_schedule, fig_audience, fig_comparison


if __name__ == '__main__':
    print("\n" + "="*80)
    print("STARTING IMOVIE COMPLETE ANALYTICS DASHBOARD")
    print("="*80)
    print("\nDashboard URL: http://127.0.0.1:8050/")
    print("\nData Period: Up to November 2025")
    print("Purpose: Data Analysis + December 2025 Marketing Strategy")
    print("\nFeatures:")
    print("  TAB 1: Data Analysis")
    print("    - Real-time filtering by Category, Language, and Rating")
    print("    - Interactive visualizations with hover details")
    print("    - Historical performance analysis")
    print("\n  TAB 2: December 2025 Marketing Strategy")
    print("    - Campaign timeline and budget allocation")
    print("    - Content release schedule")
    print("    - Target audience strategy")
    print("    - December 2025 targets vs historical performance")
    print("\nPress CTRL+C to stop the server")
    print("="*80 + "\n")
    
    app.run(debug=True, port=8050)