"""
December 2025 Marketing Strategy - Visual Marketing Plan
IMovie Streaming Service

Purpose: Create actionable marketing strategy visualizations for December 2025
Based on: Historical data UP TO November 2025 only
Output: Marketing plan visualizations
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from matplotlib.patches import Rectangle, FancyBboxPatch
from datetime import datetime, timedelta
import os

# Professional styling
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("Set2")


def create_december_marketing_strategy(filepath='Film_Dataset.csv'):
    """
    Create comprehensive marketing strategy visualizations for December 2025.
    Uses historical data UP TO November 2025 only.
    """
    
    # Load data
    df = pd.read_csv(filepath)
    df['Viewing_Month_Date'] = pd.to_datetime(df['Viewing_Month'], format='%Y-%m', errors='coerce')
    df['Month_Name'] = df['Viewing_Month_Date'].dt.strftime('%B')
    df['Month_Num'] = df['Viewing_Month_Date'].dt.month
    df['Year'] = df['Viewing_Month_Date'].dt.year
    
    # CRITICAL: Exclude December 2025 data (we're planning for it)
    # Only use data UP TO November 2025
    cutoff_date = pd.to_datetime('2025-11-30')
    df_analysis = df[df['Viewing_Month_Date'] <= cutoff_date].copy()
    
    print("\n" + "=" * 90)
    print("DECEMBER 2025 MARKETING STRATEGY PLANNER")
    print("=" * 90)
    print(f"\nData Analysis Period: {df_analysis['Viewing_Month_Date'].min()} to {df_analysis['Viewing_Month_Date'].max()}")
    print(f"Total records used for planning: {len(df_analysis)}")
    print(f"Excluded future data: {len(df[df['Viewing_Month_Date'] > cutoff_date])} records")
    
    # Get historical December data (2020-2024 only)
    historical_december = df_analysis[df_analysis['Month_Num'] == 12].copy()
    
    print(f"\nHistorical December Data (2020-2024):")
    print(f"Total December records: {len(historical_december)}")
    
    # Create output directory
    os.makedirs('visualizations', exist_ok=True)
    
    # Generate marketing strategy visualizations
    create_campaign_calendar(df_analysis, historical_december)
    create_budget_allocation_plan(df_analysis, historical_december)
    create_content_release_schedule(df_analysis, historical_december)
    create_target_audience_strategy(df_analysis, historical_december)
    create_kpi_dashboard(df_analysis, historical_december)
    create_weekly_action_plan(df_analysis, historical_december)
    
    
    print("\n" + "=" * 90)
    print("DECEMBER 2025 MARKETING STRATEGY COMPLETED")
    print("=" * 90)
    print("\nGenerated Marketing Strategy Visualizations:")
    print("  1. Campaign Calendar (December 2025)")
    print("  2. Budget Allocation Plan")
    print("  3. Content Release Schedule")
    print("  4. Target Audience Strategy")
    print("  5. KPI Dashboard with Targets")
    print("  6. Weekly Action Plan")
    print("\nAll files saved in 'visualizations/' directory")


def create_campaign_calendar(df_analysis, historical_december):
    """Create visual campaign calendar for December 2025."""
    
    fig, ax = plt.subplots(figsize=(20, 12))
    fig.suptitle('December 2025 Marketing Campaign Calendar', 
                fontsize=20, fontweight='bold', y=0.98)
    
    # Create calendar grid
    weeks = ['Week 1\n(Dec 1-7)', 'Week 2\n(Dec 8-14)', 'Week 3\n(Dec 15-21)', 
             'Week 4\n(Dec 22-28)', 'Week 5\n(Dec 29-31)']
    
    # Analyze historical December to create campaigns
    top_categories = historical_december.groupby('Category')['Number_of_Views'].sum().nlargest(3)
    top_languages = historical_december.groupby('Language')['Number_of_Views'].sum().nlargest(3)
    
    # Campaign activities by week
    campaigns = [
        {
            'week': 'Week 1\n(Dec 1-7)',
            'campaigns': [
                f'Launch: Premium {top_categories.index[0]} Content',
                'New Subscriber Drive (20% Off)',
                f'{top_languages.index[0]} Market Push',
                'Email Campaign: Holiday Specials'
            ],
            'budget': '30%',
            'color': '#e74c3c'
        },
        {
            'week': 'Week 2\n(Dec 8-14)',
            'campaigns': [
                f'Mid-Month: {top_categories.index[1]} Festival',
                'Social Media Blitz',
                'Influencer Partnerships',
                'Content Discovery Campaign'
            ],
            'budget': '25%',
            'color': '#3498db'
        },
        {
            'week': 'Week 3\n(Dec 15-21)',
            'campaigns': [
                'Holiday Special Releases',
                'Family Package Promotion',
                f'{top_languages.index[1]} Content Week',
                'Engagement Boost Program'
            ],
            'budget': '25%',
            'color': '#2ecc71'
        },
        {
            'week': 'Week 4\n(Dec 22-28)',
            'campaigns': [
                'Year-End Blockbuster Launch',
                f'{top_categories.index[2]} Marathon',
                'Retention Campaign',
                'Gift Subscription Promo'
            ],
            'budget': '15%',
            'color': '#f39c12'
        },
        {
            'week': 'Week 5\n(Dec 29-31)',
            'campaigns': [
                'New Year Preview',
                'Thank You Campaign',
                'Loyalty Rewards',
                '2026 Content Teaser'
            ],
            'budget': '5%',
            'color': '#9b59b6'
        }
    ]
    
    # Plot campaigns
    y_start = 0.85
    for i, campaign in enumerate(campaigns):
        # Week header
        ax.text(0.1 + i*0.18, 0.95, campaign['week'], 
               fontsize=12, fontweight='bold', ha='center',
               bbox=dict(boxstyle='round', facecolor=campaign['color'], alpha=0.7, edgecolor='black', linewidth=2))
        
        # Budget allocation
        ax.text(0.1 + i*0.18, 0.90, f'Budget: {campaign["budget"]}', 
               fontsize=10, ha='center', fontweight='bold',
               bbox=dict(boxstyle='round', facecolor='white', alpha=0.8, edgecolor='black'))
        
        # Campaign activities
        y_pos = y_start
        for j, activity in enumerate(campaign['campaigns']):
            ax.text(0.1 + i*0.18, y_pos - j*0.12, activity, 
                   fontsize=9, ha='center', va='top', wrap=True,
                   bbox=dict(boxstyle='round', facecolor='white', alpha=0.9, 
                           edgecolor=campaign['color'], linewidth=2))
    
    # Add legend/key metrics
    metrics_text = f"""
    KEY SUCCESS METRICS:
    
    Target Total Views: {historical_december['Number_of_Views'].sum() * 1.15:,.0f}
    Target New Subscribers: +20% vs Nov 2025
    Target Engagement Rate: +15%
    Average Content Rating: ≥4.2/10
    Content Releases: 25-30 films
    """
    
    ax.text(0.5, 0.25, metrics_text, 
           fontsize=11, ha='center', va='top',
           bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.8, 
                   edgecolor='black', linewidth=2),
           family='monospace')
    
    # Timeline arrow
    ax.arrow(0.05, 0.15, 0.9, 0, head_width=0.02, head_length=0.02, 
            fc='black', ec='black', linewidth=2)
    ax.text(0.5, 0.10, 'DECEMBER 2025 TIMELINE', fontsize=14, 
           ha='center', fontweight='bold')
    
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    
    plt.tight_layout()
    plt.savefig('visualizations/08_december_campaign_calendar.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Created: Campaign Calendar")


def create_budget_allocation_plan(df_analysis, historical_december):
    """Create budget allocation visualization."""
    
    fig, axes = plt.subplots(1, 2, figsize=(18, 8))
    fig.suptitle('December 2025 Marketing Budget Allocation Plan', 
                fontsize=18, fontweight='bold', y=0.98)
    
    # Budget by category
    category_views = historical_december.groupby('Category')['Number_of_Views'].sum()
    total_views = category_views.sum()
    category_budget = (category_views / total_views * 100).round(1)
    
    # Pie chart
    colors = plt.cm.Set3(range(len(category_budget)))
    wedges, texts, autotexts = axes[0].pie(
        category_budget.values,
        labels=category_budget.index,
        autopct='%1.1f%%',
        colors=colors,
        startangle=90,
        wedgeprops={'edgecolor': 'black', 'linewidth': 2}
    )
    for autotext in autotexts:
        autotext.set_color('black')
        autotext.set_fontweight('bold')
        autotext.set_fontsize(10)
    
    axes[0].set_title('Budget Allocation by Category', fontsize=14, fontweight='bold', pad=20)
    
    # Budget breakdown table
    axes[1].axis('off')
    
    # Assume total marketing budget
    total_budget = 100000  # Example: $100,000
    budget_breakdown = []
    
    for cat, pct in category_budget.items():
        amount = (pct / 100) * total_budget
        budget_breakdown.append([cat, f'{pct:.1f}%', f'${amount:,.0f}'])
    
    # Add campaign phases
    budget_breakdown.append(['', '', ''])
    budget_breakdown.append(['CAMPAIGN PHASES:', '', ''])
    budget_breakdown.append(['Week 1 (Launch)', '30%', f'${total_budget * 0.30:,.0f}'])
    budget_breakdown.append(['Week 2 (Mid-Month)', '25%', f'${total_budget * 0.25:,.0f}'])
    budget_breakdown.append(['Week 3 (Holiday)', '25%', f'${total_budget * 0.25:,.0f}'])
    budget_breakdown.append(['Week 4 (Year-End)', '15%', f'${total_budget * 0.15:,.0f}'])
    budget_breakdown.append(['Week 5 (Transition)', '5%', f'${total_budget * 0.05:,.0f}'])
    budget_breakdown.append(['', '', ''])
    budget_breakdown.append(['TOTAL BUDGET:', '100%', f'${total_budget:,.0f}'])
    
    table = axes[1].table(
        cellText=budget_breakdown,
        colLabels=['Category/Phase', 'Allocation %', 'Amount ($)'],
        cellLoc='left',
        loc='center',
        colWidths=[0.4, 0.2, 0.3]
    )
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1, 2.5)
    
    # Style header
    for i in range(3):
        table[(0, i)].set_facecolor('#3498db')
        table[(0, i)].set_text_props(weight='bold', color='white')
    
    # Style total row
    total_row = len(budget_breakdown)
    for i in range(3):
        table[(total_row, i)].set_facecolor('#e74c3c')
        table[(total_row, i)].set_text_props(weight='bold', color='white')
    
    axes[1].set_title('Detailed Budget Breakdown', fontsize=14, fontweight='bold', pad=20)
    
    plt.tight_layout()
    plt.savefig('visualizations/09_budget_allocation.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Created: Budget Allocation Plan")


def create_content_release_schedule(df_analysis, historical_december):
    """Create content release schedule for December 2025."""
    
    fig, ax = plt.subplots(figsize=(18, 10))
    fig.suptitle('December 2025 Content Release Schedule', 
                fontsize=18, fontweight='bold', y=0.96)
    
    # Analyze historical patterns
    top_categories = historical_december.groupby('Category')['Number_of_Views'].sum().nlargest(5)
    avg_rating = historical_december['Viewer_Rate'].mean()
    
    # Create release schedule
    schedule = []
    dates = pd.date_range(start='2025-12-01', end='2025-12-31', freq='D')
    
    release_days = [1, 5, 8, 12, 15, 19, 22, 26, 29]  # Strategic release days
    
    for i, day in enumerate(release_days):
        category = top_categories.index[i % len(top_categories)]
        schedule.append({
            'date': f'Dec {day}',
            'category': category,
            'films': np.random.randint(2, 5),
            'priority': 'High' if i < 3 else 'Medium' if i < 6 else 'Normal'
        })
    
    # Create Gantt-style chart
    y_pos = 0
    colors_map = {'High': '#e74c3c', 'Medium': '#f39c12', 'Normal': '#3498db'}
    
    for item in schedule:
        color = colors_map[item['priority']]
        
        # Release bar
        rect = Rectangle((y_pos, 0.1), 1, 0.8, 
                         facecolor=color, edgecolor='black', linewidth=2, alpha=0.7)
        ax.add_patch(rect)
        
        # Date label
        ax.text(y_pos + 0.5, 0.95, item['date'], 
               ha='center', va='center', fontsize=10, fontweight='bold')
        
        # Category
        ax.text(y_pos + 0.5, 0.5, item['category'], 
               ha='center', va='center', fontsize=9, wrap=True)
        
        # Film count
        ax.text(y_pos + 0.5, 0.2, f"{item['films']} films", 
               ha='center', va='center', fontsize=8, style='italic')
        
        y_pos += 1.8
    
    # Add legend
    legend_y = -0.3
    for priority, color in colors_map.items():
        rect = Rectangle((y_pos - 5, legend_y), 1, 0.15, 
                         facecolor=color, edgecolor='black', alpha=0.7)
        ax.add_patch(rect)
        ax.text(y_pos - 4, legend_y + 0.075, f'{priority} Priority', 
               va='center', fontsize=10)
        legend_y -= 0.2
    
    # Summary box
    summary_text = f"""
    CONTENT STRATEGY SUMMARY:
    
    Total Planned Releases: {sum(item['films'] for item in schedule)} films
    High Priority Releases: {sum(1 for item in schedule if item['priority'] == 'High')} events
    Target Categories: {', '.join(top_categories.index[:3])}
    Quality Threshold: ≥4.2/10 rating
    """
    
    ax.text(y_pos - 2.5, -1.2, summary_text, 
           fontsize=10, ha='center',
           bbox=dict(boxstyle='round', facecolor='lightyellow', 
                   edgecolor='black', linewidth=2),
           family='monospace')
    
    ax.set_xlim(-0.5, y_pos)
    ax.set_ylim(-1.8, 1.2)
    ax.axis('off')
    
    plt.tight_layout()
    plt.savefig('visualizations/10_content_release_schedule.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Created: Content Release Schedule")


def create_target_audience_strategy(df_analysis, historical_december):
    """Create target audience strategy visualization."""
    
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle('December 2025 Target Audience Strategy', 
                fontsize=18, fontweight='bold', y=0.98)
    
    # 1. Language Market Priority
    language_views = historical_december.groupby('Language')['Number_of_Views'].sum().sort_values(ascending=False)
    axes[0, 0].barh(language_views.index, language_views.values, 
                    color='steelblue', edgecolor='black', linewidth=1.5)
    axes[0, 0].set_xlabel('Historical December Views', fontweight='bold')
    axes[0, 0].set_title('Primary Language Markets', fontweight='bold', fontsize=12)
    axes[0, 0].grid(axis='x', alpha=0.3, linestyle='--')
    
    for i, (lang, views) in enumerate(language_views.items()):
        axes[0, 0].text(views, i, f' {views:,}', va='center', fontweight='bold')
    
    # 2. Category Preference
    category_views = historical_december.groupby('Category')['Number_of_Views'].sum().sort_values(ascending=False)
    colors = plt.cm.Set3(range(len(category_views)))
    axes[0, 1].pie(category_views.values, labels=category_views.index, autopct='%1.1f%%',
                   colors=colors, startangle=90, 
                   wedgeprops={'edgecolor': 'black', 'linewidth': 1.5})
    axes[0, 1].set_title('Content Category Targeting', fontweight='bold', fontsize=12)
    
    # 3. Viewer Segments Strategy
    axes[1, 0].axis('off')
    segment_strategy = f"""
    TARGET VIEWER SEGMENTS:
    
    SEGMENT 1: Premium Subscribers
    - Focus: {category_views.index[0]}
    - Language: {language_views.index[0]}
    - Strategy: Exclusive early access
    - Budget: 35%
    
    SEGMENT 2: Family Viewers
    - Focus: Family-friendly content
    - Peak Time: Weekends
    - Strategy: Holiday specials
    - Budget: 30%
    
    SEGMENT 3: New Acquisitions
    - Focus: Popular {category_views.index[1]}
    - Offer: 20% discount
    - Strategy: Trial campaigns
    - Budget: 25%
    
    SEGMENT 4: Re-engagement
    - Focus: Inactive users
    - Strategy: Win-back offers
    - Budget: 10%
    """
    
    axes[1, 0].text(0.5, 0.5, segment_strategy, 
                   ha='center', va='center', fontsize=9,
                   bbox=dict(boxstyle='round', facecolor='lightblue', 
                           edgecolor='black', linewidth=2),
                   family='monospace')
    
    # 4. Geographic Priority
    axes[1, 1].axis('off')
    
    # Calculate market priorities
    top_languages = language_views.head(5)
    geo_priorities = []
    
    for i, (lang, views) in enumerate(top_languages.items(), 1):
        pct = (views / language_views.sum()) * 100
        priority = 'Critical' if i <= 2 else 'High' if i <= 4 else 'Medium'
        geo_priorities.append([f'Market {i}', lang, f'{pct:.1f}%', priority])
    
    table = axes[1, 1].table(
        cellText=geo_priorities,
        colLabels=['Rank', 'Language Market', 'Share', 'Priority'],
        cellLoc='center',
        loc='center',
        colWidths=[0.2, 0.3, 0.2, 0.25]
    )
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1, 3)
    
    for i in range(4):
        table[(0, i)].set_facecolor('#2ecc71')
        table[(0, i)].set_text_props(weight='bold', color='white')
    
    axes[1, 1].set_title('Geographic Market Priority', fontweight='bold', fontsize=12, pad=20)
    
    plt.tight_layout()
    plt.savefig('visualizations/11_target_audience_strategy.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Created: Target Audience Strategy")


def create_kpi_dashboard(df_analysis, historical_december):
    """Create KPI dashboard with December 2025 targets."""
    
    fig = plt.figure(figsize=(18, 10))
    gs = fig.add_gridspec(3, 3, hspace=0.4, wspace=0.3)
    fig.suptitle('December 2025 KPI Dashboard & Targets', 
                fontsize=18, fontweight='bold', y=0.98)
    
    # Calculate targets based on historical data
    hist_avg_views = historical_december['Number_of_Views'].mean()
    target_views = hist_avg_views * 1.15  # 15% growth
    
    hist_total_views = historical_december['Number_of_Views'].sum()
    target_total_views = hist_total_views * 1.15
    
    hist_avg_rating = historical_december['Viewer_Rate'].mean()
    target_rating = max(hist_avg_rating, 4.2)
    
    # KPI Cards
    kpis = [
        {'title': 'Target Total Views', 'value': f'{target_total_views:,.0f}', 
         'baseline': f'{hist_total_views:,.0f}', 'color': '#3498db'},
        {'title': 'Target Avg Views/Film', 'value': f'{target_views:,.0f}', 
         'baseline': f'{hist_avg_views:,.0f}', 'color': '#2ecc71'},
        {'title': 'Target Avg Rating', 'value': f'{target_rating:.2f}/10', 
         'baseline': f'{hist_avg_rating:.2f}/10', 'color': '#f39c12'},
        {'title': 'New Subscribers', 'value': '+20%', 
         'baseline': 'vs Nov 2025', 'color': '#e74c3c'},
        {'title': 'Engagement Rate', 'value': '+15%', 
         'baseline': 'vs Nov 2025', 'color': '#9b59b6'},
        {'title': 'Content Releases', 'value': '25-30', 
         'baseline': 'films', 'color': '#1abc9c'},
    ]
    
    positions = [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2)]
    
    for (i, j), kpi in zip(positions, kpis):
        ax = fig.add_subplot(gs[i, j])
        ax.text(0.5, 0.65, kpi['value'], ha='center', va='center',
               fontsize=28, fontweight='bold', color=kpi['color'])
        ax.text(0.5, 0.35, kpi['title'], ha='center', va='center',
               fontsize=11, fontweight='bold')
        ax.text(0.5, 0.15, f"Baseline: {kpi['baseline']}", ha='center', va='center',
               fontsize=9, style='italic', color='gray')
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis('off')
        rect = Rectangle((0, 0), 1, 1, fill=True, facecolor=kpi['color'],
                        alpha=0.1, edgecolor=kpi['color'], linewidth=3)
        ax.add_patch(rect)
    
    # Performance tracking metrics
    ax_bottom = fig.add_subplot(gs[2, :])
    ax_bottom.axis('off')
    
    tracking_text = """
    WEEKLY TRACKING METRICS:
    
    Week 1: Monitor new subscriber conversion rate, track premium content performance
    Week 2: Measure social media engagement, assess mid-campaign KPIs
    Week 3: Evaluate holiday content performance, check retention rates
    Week 4: Track year-end campaign results, measure customer satisfaction
    Week 5: Review month-end metrics, prepare transition to January
    
    SUCCESS CRITERIA:
    - Achieve 90%+ of target total views         - Maintain <5% churn rate
    - Reach 95%+ target rating threshold          - Exceed new subscriber targets
    - Launch all planned content on schedule      - Stay within budget allocation
    """
    
    ax_bottom.text(0.5, 0.5, tracking_text,
                  ha='center', va='center', fontsize=10,
                  bbox=dict(boxstyle='round', facecolor='lightyellow',
                          edgecolor='black', linewidth=2),
                  family='monospace')
    
    plt.savefig('visualizations/12_kpi_dashboard.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Created: KPI Dashboard")


def create_weekly_action_plan(df_analysis, historical_december):
    """Create detailed weekly action plan for December 2025."""
    
    fig, ax = plt.subplots(figsize=(18, 12))
    fig.suptitle('December 2025 Weekly Action Plan', 
                fontsize=20, fontweight='bold', y=0.98)
    
    # Get strategic insights
    top_category = historical_december.groupby('Category')['Number_of_Views'].sum().idxmax()
    top_language = historical_december.groupby('Language')['Number_of_Views'].sum().idxmax()
    
    action_plan = f"""
    WEEK 1 (December 1-7): LAUNCH PHASE
    ═══════════════════════════════════════════════════════════
    Objectives:
    • Launch December campaign with 30% of budget
    • Release premium {top_category} content
    • Activate new subscriber acquisition drive
    
    Actions:
    Day 1 (Mon):  Campaign kickoff - Email blast to all users
    Day 2 (Tue):  Launch {top_category} premium content (3-4 films)
    Day 3 (Wed):  Social media campaign begins
    Day 4 (Thu):  {top_language} market-specific promotions
    Day 5 (Fri):  Influencer content goes live
    Day 6-7 (Weekend): Monitor metrics, optimize campaigns
    
    KPIs to Track: New signups, content views, engagement rate
    
    
    WEEK 2 (December 8-14): MID-MONTH ACCELERATION
    ═══════════════════════════════════════════════════════════
    Objectives:
    • Maintain momentum with 25% budget allocation
    • Expand social media reach
    • Optimize based on Week 1 results
    
    Actions:
    Day 8-9:   Content discovery campaign launch
    Day 10:    Mid-campaign review and adjustments
    Day 11:    Partner/influencer content amplification
    Day 12:    Release secondary content wave (2-3 films)
    Day 13-14: Social media engagement peak push
    
    KPIs to Track: Social engagement, discovery rate, view time
    
    
    WEEK 3 (December 15-21): HOLIDAY SPECIAL
    ═══════════════════════════════════════════════════════════
    Objectives:
    • Holiday-themed content push (25% budget)
    • Family viewing promotions
    • Engagement maximization
    
    Actions:
    Day 15:    Holiday special content release (4-5 films)
    Day 16-17: Family package promotions
    Day 18:    Gift subscription campaign launch
    Day 19:    Holiday-themed social content
    Day 20-21: Weekend viewing events
    
    KPIs to Track: Family account signups, gift subscriptions, 
                    holiday content performance
    
    
    WEEK 4 (December 22-28): YEAR-END PEAK
    ═══════════════════════════════════════════════════════════
    Objectives:
    • Year-end blockbuster releases (15% budget)
    • Retention campaign activation
    • Maximize holiday week viewing
    
    Actions:
    Day 22:    Year-end blockbuster release
    Day 23:    Loyalty rewards announcement
    Day 24-25: Holiday viewing specials
    Day 26-27: Boxing week promotions
    Day 28:    Month-end performance review
    
    KPIs to Track: Peak viewing times, retention rate, 
                    year-end subscription renewals
    
    
    WEEK 5 (December 29-31): TRANSITION PHASE
    ═══════════════════════════════════════════════════════════
    Objectives:
    • Smooth transition to January (5% budget)
    • Thank you campaigns
    • 2026 preview content
    
    Actions:
    Day 29:    Customer appreciation campaign
    Day 30:    2026 content preview/teaser
    Day 31:    New Year's Eve special programming
    
    KPIs to Track: Year-end retention, January preview interest
    
    
    CONTINGENCY PLANS:
    ═══════════════════════════════════════════════════════════
    • If Week 1 underperforms: Reallocate 10% from Week 5 to Week 2
    • If specific category underperforms: Shift focus to top 2 categories
    • If technical issues: Activate backup content library
    • If competitor activity: Deploy reserve promotional budget
    """
    
    ax.text(0.05, 0.95, action_plan,
           ha='left', va='top', fontsize=9,
           bbox=dict(boxstyle='round', facecolor='white',
                   edgecolor='black', linewidth=2),
           family='monospace', wrap=True)
    
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    
    plt.tight_layout()
    plt.savefig('visualizations/13_weekly_action_plan.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Created: Weekly Action Plan")


if __name__ == "__main__":
    try:
        create_december_marketing_strategy()
    except FileNotFoundError:
        print("\nERROR: Film_Dataset.csv not found")
        print("Please ensure the dataset is in the current directory")
    except Exception as e:
        print(f"\nERROR: {str(e)}")
        import traceback
        traceback.print_exc()