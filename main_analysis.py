"""
IMovie Marketing Strategy Analysis
Team: FC211020, FC211033, FC211036, FC211017, FC211019, FC212027
Purpose: December 2025 marketing strategy based on historical data
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
import os

warnings.filterwarnings('ignore')

# Set professional visualization style
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("Set2")
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = 'white'


class IMovieAnalyzer:
    """
    Main analyzer class for IMovie streaming data analysis.
    
    This class handles data loading, preprocessing, exploratory analysis,
    and visualization generation for marketing strategy planning.
    """
    
    def __init__(self, filepath):
        """
        Initialize analyzer with dataset.
        
        Args:
            filepath (str): Path to the CSV dataset
        """
        self.df = None
        self.filepath = filepath
        self.output_dir = 'visualizations'
        self.cutoff_date = '2025-11-30'  # Analysis cutoff date
        self._ensure_output_directory()
        self._load_and_prepare_data()
        
    def _ensure_output_directory(self):
        """Create output directory if it doesn't exist."""
        os.makedirs(self.output_dir, exist_ok=True)
        
    def _load_and_prepare_data(self):
        """Load and prepare data for analysis."""
        try:
            print("=" * 80)
            print("DATA PREPARATION AND CLEANING")
            print("=" * 80)
            
            self.df = pd.read_csv(self.filepath)
            print(f"\nDataset loaded successfully")
            print(f"Initial shape: {self.df.shape[0]} rows, {self.df.shape[1]} columns")
            
            # Data type conversion and feature engineering
            self.df['Release_Date'] = pd.to_datetime(self.df['Release_Date'], errors='coerce')
            self.df['Release_Year'] = self.df['Release_Date'].dt.year
            self.df['Release_Month_Num'] = self.df['Release_Date'].dt.month
            self.df['Viewer_Rate'] = pd.to_numeric(self.df['Viewer_Rate'], errors='coerce')
            
            # Viewing month features
            self.df['Viewing_Month_Date'] = pd.to_datetime(
                self.df['Viewing_Month'], 
                format='%Y-%m', 
                errors='coerce'
            )
            self.df['Month_Name'] = self.df['Viewing_Month_Date'].dt.strftime('%B')
            self.df['Month_Num'] = self.df['Viewing_Month_Date'].dt.month
            self.df['Viewing_Year'] = self.df['Viewing_Month_Date'].dt.year
            
            # FILTER DATA: Keep only records up to November 2025
            original_count = len(self.df)
            self.df = self.df[self.df['Viewing_Month_Date'] <= self.cutoff_date].copy()
            filtered_count = len(self.df)
            
            print(f"\n*** DATA FILTERING APPLIED ***")
            print(f"Cutoff Date: {self.cutoff_date} (November 2025)")
            print(f"Records excluded: {original_count - filtered_count}")
            print(f"Final dataset shape: {filtered_count} rows, {self.df.shape[1]} columns")
            
            # Check for missing values
            missing = self.df.isnull().sum()
            if missing.sum() > 0:
                print("\nMissing Values Detected:")
                print(missing[missing > 0])
            else:
                print("\nNo missing values detected")
            
            print(f"\nAnalysis Date Range:")
            print(f"  Earliest viewing: {self.df['Viewing_Month_Date'].min().strftime('%B %Y')}")
            print(f"  Latest viewing: {self.df['Viewing_Month_Date'].max().strftime('%B %Y')}")
            print(f"  Total months: {self.df['Viewing_Month'].nunique()}")
            
            print("\nData preparation completed successfully")
            
        except Exception as e:
            print(f"Error loading data: {str(e)}")
            raise
        
    def exploratory_analysis(self):
        """Perform comprehensive exploratory data analysis."""
        print("\n" + "=" * 80)
        print("EXPLORATORY DATA ANALYSIS")
        print("(Data up to November 2025)")
        print("=" * 80)
        
        # Statistical summary
        print("\n1. STATISTICAL SUMMARY")
        print("-" * 80)
        summary_stats = self.df[['Viewer_Rate', 'Number_of_Views']].describe()
        print(summary_stats.to_string())
        
        # Category distribution
        print("\n2. CATEGORY DISTRIBUTION")
        print("-" * 80)
        category_dist = self.df['Category'].value_counts()
        print(category_dist.to_string())
        
        # Language distribution
        print("\n3. LANGUAGE DISTRIBUTION")
        print("-" * 80)
        language_dist = self.df['Language'].value_counts()
        print(language_dist.to_string())
        
        # Viewing month distribution
        print("\n4. VIEWING MONTH DISTRIBUTION (Last 12 months)")
        print("-" * 80)
        month_dist = self.df['Viewing_Month'].value_counts().sort_index()
        print(month_dist.tail(12).to_string())
        
        # Top rated films
        print("\n5. TOP 10 HIGHEST RATED FILMS")
        print("-" * 80)
        top_rated = self.df.nlargest(10, 'Viewer_Rate')[
            ['Film_Name', 'Category', 'Language', 'Viewer_Rate', 'Number_of_Views']
        ]
        print(top_rated.to_string(index=False))
        
        # Most viewed films
        print("\n6. TOP 10 MOST VIEWED FILMS")
        print("-" * 80)
        most_viewed = self.df.nlargest(10, 'Number_of_Views')[
            ['Film_Name', 'Category', 'Language', 'Viewer_Rate', 'Number_of_Views']
        ]
        print(most_viewed.to_string(index=False))
        
    def create_visualizations(self):
        """Generate all visualizations for the marketing report."""
        print("\n" + "=" * 80)
        print("GENERATING VISUALIZATIONS")
        print("=" * 80)
        
        viz_methods = [
            ('Category Performance Analysis', self._plot_category_performance),
            ('Monthly Viewing Trends', self._plot_monthly_trends),
            ('Language Preference Analysis', self._plot_language_analysis),
            ('Rating vs Views Correlation', self._plot_rating_views_correlation),
            ('Top Performing Content', self._plot_top_performers),
            ('Executive Dashboard Overview', self._create_dashboard_view)
        ]
        
        for viz_name, viz_method in viz_methods:
            try:
                viz_method()
                print(f"✓ Created: {viz_name}")
            except Exception as e:
                print(f"✗ Error creating {viz_name}: {str(e)}")
        
        print(f"\nAll visualizations saved to '{self.output_dir}/' directory")
        
    def _plot_category_performance(self):
        """Analyze and visualize category performance metrics."""
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle('Category Performance Analysis\n(Data up to November 2025)', 
                    fontsize=16, fontweight='bold', y=0.995)
        
        # Total views by category
        category_views = self.df.groupby('Category')['Number_of_Views'].sum().sort_values(ascending=False)
        axes[0, 0].barh(category_views.index, category_views.values, color='steelblue', edgecolor='black', alpha=0.7)
        axes[0, 0].set_xlabel('Total Views', fontweight='bold')
        axes[0, 0].set_title('Total Views by Category')
        axes[0, 0].grid(axis='x', alpha=0.3, linestyle='--')
        
        # Average rating by category
        category_rating = self.df.groupby('Category')['Viewer_Rate'].mean().sort_values(ascending=False)
        axes[0, 1].barh(category_rating.index, category_rating.values, color='coral', edgecolor='black', alpha=0.7)
        axes[0, 1].set_xlabel('Average Rating', fontweight='bold')
        axes[0, 1].set_title('Average Rating by Category')
        axes[0, 1].grid(axis='x', alpha=0.3, linestyle='--')
        axes[0, 1].set_xlim([0, 5])
        
        # Number of films per category
        category_count = self.df['Category'].value_counts().sort_values(ascending=False)
        axes[1, 0].bar(range(len(category_count)), category_count.values, 
                       color='lightgreen', edgecolor='black', alpha=0.7)
        axes[1, 0].set_xticks(range(len(category_count)))
        axes[1, 0].set_xticklabels(category_count.index, rotation=45, ha='right')
        axes[1, 0].set_ylabel('Number of Films', fontweight='bold')
        axes[1, 0].set_title('Content Volume by Category')
        axes[1, 0].grid(axis='y', alpha=0.3, linestyle='--')
        
        # Average views per film by category
        views_per_film = self.df.groupby('Category')['Number_of_Views'].mean().sort_values(ascending=False)
        axes[1, 1].barh(views_per_film.index, views_per_film.values, color='plum', edgecolor='black', alpha=0.7)
        axes[1, 1].set_xlabel('Average Views per Film', fontweight='bold')
        axes[1, 1].set_title('Engagement Rate by Category')
        axes[1, 1].grid(axis='x', alpha=0.3, linestyle='--')
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/01_category_performance.png', dpi=300, bbox_inches='tight')
        plt.close()
        
    def _plot_monthly_trends(self):
        """Visualize monthly viewing trends and patterns."""
        fig, axes = plt.subplots(2, 1, figsize=(16, 10))
        fig.suptitle('Monthly Viewing Trends Analysis\n(Data up to November 2025)', 
                    fontsize=16, fontweight='bold', y=0.995)
        
        # Get last 12 months of data
        last_12_months = self.df.nlargest(12, 'Viewing_Month_Date')['Viewing_Month'].unique()
        df_recent = self.df[self.df['Viewing_Month'].isin(last_12_months)]
        
        monthly_views = df_recent.groupby('Viewing_Month')['Number_of_Views'].sum().sort_index()
        
        if len(monthly_views) > 0:
            axes[0].plot(range(len(monthly_views)), monthly_views.values, 
                        marker='o', linewidth=2.5, markersize=8, color='steelblue')
            axes[0].fill_between(range(len(monthly_views)), monthly_views.values, alpha=0.3, color='steelblue')
            axes[0].set_xticks(range(len(monthly_views)))
            axes[0].set_xticklabels(monthly_views.index, rotation=45, ha='right')
            axes[0].set_ylabel('Total Views', fontweight='bold')
            axes[0].set_title('Total Views by Month (Last 12 Months)')
            axes[0].grid(True, alpha=0.3, linestyle='--')
            
            # Highlight November 2025 if present
            nov_2025_mask = monthly_views.index == '2025-11'
            if nov_2025_mask.any():
                nov_idx = np.where(nov_2025_mask)[0][0]
                axes[0].scatter(nov_idx, monthly_views.iloc[nov_idx], 
                              color='red', s=200, zorder=5, edgecolor='black', linewidth=2)
                axes[0].annotate('November 2025\n(Latest Data)', 
                               xy=(nov_idx, monthly_views.iloc[nov_idx]),
                               xytext=(nov_idx, monthly_views.iloc[nov_idx] * 1.15),
                               arrowprops=dict(arrowstyle='->', color='red', lw=2),
                               fontsize=10, fontweight='bold', ha='center')
        
        # Category distribution across recent months
        monthly_category = df_recent.groupby(['Viewing_Month', 'Category'])['Number_of_Views'].sum().unstack(fill_value=0)
        monthly_category = monthly_category.sort_index()
        
        if len(monthly_category) > 0:
            monthly_category.plot(kind='bar', stacked=True, ax=axes[1], width=0.8, edgecolor='black', linewidth=0.5)
            axes[1].set_xlabel('Month', fontweight='bold')
            axes[1].set_ylabel('Views', fontweight='bold')
            axes[1].set_title('Category Distribution Across Months')
            axes[1].tick_params(axis='x', rotation=45)
            axes[1].legend(title='Category', bbox_to_anchor=(1.05, 1), loc='upper left', frameon=True)
            axes[1].grid(axis='y', alpha=0.3, linestyle='--')
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/02_monthly_trends.png', dpi=300, bbox_inches='tight')
        plt.close()
        
    def _plot_language_analysis(self):
        """Analyze and visualize language preferences."""
        fig, axes = plt.subplots(1, 2, figsize=(16, 6))
        fig.suptitle('Language Preference Analysis\n(Data up to November 2025)', 
                    fontsize=16, fontweight='bold', y=0.98)
        
        # Language distribution (pie chart)
        language_counts = self.df['Language'].value_counts()
        colors = plt.cm.Set3(range(len(language_counts)))
        
        wedges, texts, autotexts = axes[0].pie(
            language_counts.values, 
            labels=language_counts.index, 
            autopct='%1.1f%%',
            colors=colors, 
            startangle=90,
            wedgeprops={'edgecolor': 'black', 'linewidth': 1}
        )
        for autotext in autotexts:
            autotext.set_color('black')
            autotext.set_fontweight('bold')
        axes[0].set_title('Content Distribution by Language')
        
        # Views by language
        language_views = self.df.groupby('Language')['Number_of_Views'].sum().sort_values(ascending=False)
        axes[1].barh(language_views.index, language_views.values, 
                    color=colors[:len(language_views)], edgecolor='black', alpha=0.7)
        axes[1].set_xlabel('Total Views', fontweight='bold')
        axes[1].set_title('Total Views by Language')
        axes[1].grid(axis='x', alpha=0.3, linestyle='--')
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/03_language_analysis.png', dpi=300, bbox_inches='tight')
        plt.close()
        
    def _plot_rating_views_correlation(self):
        """Analyze correlation between ratings and views."""
        fig, axes = plt.subplots(1, 2, figsize=(16, 6))
        fig.suptitle('Rating vs Views Correlation Analysis\n(Data up to November 2025)', 
                    fontsize=16, fontweight='bold', y=0.98)
        
        # Scatter plot
        scatter = axes[0].scatter(
            self.df['Viewer_Rate'], 
            self.df['Number_of_Views'], 
            alpha=0.5, 
            c=self.df['Number_of_Views'], 
            cmap='viridis', 
            s=30,
            edgecolors='black',
            linewidth=0.5
        )
        axes[0].set_xlabel('Viewer Rating', fontweight='bold')
        axes[0].set_ylabel('Number of Views', fontweight='bold')
        axes[0].set_title('Rating vs Views Scatter Plot')
        axes[0].grid(True, alpha=0.3, linestyle='--')
        
        # Add colorbar
        cbar = plt.colorbar(scatter, ax=axes[0])
        cbar.set_label('Number of Views', fontweight='bold')
        
        # Calculate and display correlation
        correlation = self.df['Viewer_Rate'].corr(self.df['Number_of_Views'])
        axes[0].text(
            0.05, 0.95, 
            f'Correlation: {correlation:.3f}', 
            transform=axes[0].transAxes, 
            fontsize=12,
            verticalalignment='top', 
            bbox=dict(boxstyle='round', facecolor='white', alpha=0.8, edgecolor='black')
        )
        
        # Rating distribution
        axes[1].hist(
            self.df['Viewer_Rate'], 
            bins=20, 
            color='skyblue', 
            edgecolor='black', 
            alpha=0.7
        )
        axes[1].set_xlabel('Viewer Rating', fontweight='bold')
        axes[1].set_ylabel('Frequency', fontweight='bold')
        axes[1].set_title('Rating Distribution')
        mean_rating = self.df['Viewer_Rate'].mean()
        axes[1].axvline(
            mean_rating, 
            color='red', 
            linestyle='--', 
            linewidth=2, 
            label=f'Mean: {mean_rating:.2f}'
        )
        axes[1].legend(frameon=True, loc='upper left')
        axes[1].grid(axis='y', alpha=0.3, linestyle='--')
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/04_rating_views_correlation.png', dpi=300, bbox_inches='tight')
        plt.close()
        
    def _plot_top_performers(self):
        """Visualize top performing content by views and ratings."""
        fig, axes = plt.subplots(2, 1, figsize=(16, 10))
        fig.suptitle('Top Performing Content\n(Data up to November 2025)', 
                    fontsize=16, fontweight='bold', y=0.995)
        
        # Top 15 by views
        top_views = self.df.nlargest(15, 'Number_of_Views')
        axes[0].barh(range(len(top_views)), top_views['Number_of_Views'].values, 
                    color='steelblue', edgecolor='black', alpha=0.7)
        axes[0].set_yticks(range(len(top_views)))
        axes[0].set_yticklabels(top_views['Film_Name'].values, fontsize=9)
        axes[0].set_xlabel('Number of Views', fontweight='bold')
        axes[0].set_title('Top 15 Most Viewed Films')
        axes[0].invert_yaxis()
        axes[0].grid(axis='x', alpha=0.3, linestyle='--')
        
        # Top 15 by rating
        top_rated = self.df.nlargest(15, 'Viewer_Rate')
        axes[1].barh(range(len(top_rated)), top_rated['Viewer_Rate'].values, 
                    color='coral', edgecolor='black', alpha=0.7)
        axes[1].set_yticks(range(len(top_rated)))
        axes[1].set_yticklabels(top_rated['Film_Name'].values, fontsize=9)
        axes[1].set_xlabel('Viewer Rating', fontweight='bold')
        axes[1].set_title('Top 15 Highest Rated Films')
        axes[1].invert_yaxis()
        axes[1].set_xlim([0, 5])
        axes[1].grid(axis='x', alpha=0.3, linestyle='--')
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/05_top_performers.png', dpi=300, bbox_inches='tight')
        plt.close()
        
    def _create_dashboard_view(self):
        """Create comprehensive executive dashboard visualization."""
        fig = plt.figure(figsize=(20, 12))
        gs = fig.add_gridspec(3, 3, hspace=0.35, wspace=0.3)
        
        fig.suptitle('IMovie Analytics Dashboard - December 2025 Marketing Strategy\n(Data Analysis up to November 2025)', 
                    fontsize=18, fontweight='bold', y=0.98)
        
        # KPI Cards
        ax1 = fig.add_subplot(gs[0, 0])
        self._create_kpi_card(ax1, 'Total Films', f"{len(self.df):,}", 'lightblue')
        
        ax2 = fig.add_subplot(gs[0, 1])
        self._create_kpi_card(ax2, 'Total Views', f"{self.df['Number_of_Views'].sum():,}", 'lightgreen')
        
        ax3 = fig.add_subplot(gs[0, 2])
        self._create_kpi_card(ax3, 'Average Rating', f"{self.df['Viewer_Rate'].mean():.2f}/10", 'lightcoral')
        
        # Category performance bar chart
        ax4 = fig.add_subplot(gs[1, :2])
        category_views = self.df.groupby('Category')['Number_of_Views'].sum().sort_values(ascending=False)
        bars = ax4.bar(range(len(category_views)), category_views.values, 
                      color='steelblue', edgecolor='black', alpha=0.7)
        ax4.set_xticks(range(len(category_views)))
        ax4.set_xticklabels(category_views.index, rotation=45, ha='right')
        ax4.set_ylabel('Total Views', fontweight='bold')
        ax4.set_title('Views by Category', fontweight='bold')
        ax4.grid(axis='y', alpha=0.3, linestyle='--')
        
        # Add value labels on bars
        for i, bar in enumerate(bars):
            height = bar.get_height()
            ax4.text(bar.get_x() + bar.get_width()/2., height,
                    f'{int(height):,}',
                    ha='center', va='bottom', fontsize=8)
        
        # Language distribution pie chart
        ax5 = fig.add_subplot(gs[1, 2])
        language_counts = self.df['Language'].value_counts()
        colors = plt.cm.Set3(range(len(language_counts)))
        wedges, texts, autotexts = ax5.pie(
            language_counts.values, 
            labels=language_counts.index, 
            autopct='%1.1f%%',
            startangle=90,
            colors=colors,
            wedgeprops={'edgecolor': 'black', 'linewidth': 1}
        )
        for autotext in autotexts:
            autotext.set_color('black')
            autotext.set_fontsize(8)
        ax5.set_title('Language Distribution', fontweight='bold')
        
        # Monthly trend line chart (last 12 months)
        ax6 = fig.add_subplot(gs[2, :])
        last_12_months = self.df.nlargest(12, 'Viewing_Month_Date')['Viewing_Month'].unique()
        df_recent = self.df[self.df['Viewing_Month'].isin(last_12_months)]
        monthly_views = df_recent.groupby('Viewing_Month')['Number_of_Views'].sum().sort_index()
        
        ax6.plot(range(len(monthly_views)), monthly_views.values, 
                marker='o', linewidth=3, markersize=10, color='steelblue')
        ax6.fill_between(range(len(monthly_views)), monthly_views.values, alpha=0.3, color='steelblue')
        ax6.set_xticks(range(len(monthly_views)))
        ax6.set_xticklabels(monthly_views.index, rotation=45, ha='right')
        ax6.set_ylabel('Total Views', fontweight='bold')
        ax6.set_title('Monthly Viewing Trends (Last 12 Months)', fontweight='bold')
        ax6.grid(True, alpha=0.3, linestyle='--')
        
        # Highlight November 2025
        nov_2025_mask = monthly_views.index == '2025-11'
        if nov_2025_mask.any():
            nov_idx = np.where(nov_2025_mask)[0][0]
            ax6.scatter(nov_idx, monthly_views.iloc[nov_idx], 
                       color='red', s=300, zorder=5, edgecolor='black', linewidth=2)
        
        plt.savefig(f'{self.output_dir}/06_executive_dashboard.png', dpi=300, bbox_inches='tight')
        plt.close()
        
    def _create_kpi_card(self, ax, title, value, color):
        """
        Create a KPI card visualization.
        
        Args:
            ax: Matplotlib axis object
            title (str): KPI title
            value (str): KPI value
            color (str): Background color
        """
        ax.text(0.5, 0.6, str(value), ha='center', va='center', 
               fontsize=32, fontweight='bold', family='monospace')
        ax.text(0.5, 0.3, title, ha='center', va='center', 
               fontsize=14, fontweight='bold')
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis('off')
        rect = plt.Rectangle((0, 0), 1, 1, fill=True, facecolor=color, 
                            alpha=0.3, edgecolor='black', linewidth=2)
        ax.add_patch(rect)
        
    def generate_insights(self):
        """Generate strategic marketing insights and recommendations."""
        print("\n" + "=" * 80)
        print("STRATEGIC INSIGHTS FOR DECEMBER 2025 MARKETING CAMPAIGN")
        print("(Based on data up to November 2025)")
        print("=" * 80)
        
        insights = []
        
        # Performance by category
        insights.append("\n1. TOP PERFORMING CATEGORIES")
        insights.append("-" * 80)
        top_categories = self.df.groupby('Category')['Number_of_Views'].sum().nlargest(3)
        for i, (cat, views) in enumerate(top_categories.items(), 1):
            pct = (views / self.df['Number_of_Views'].sum()) * 100
            insights.append(f"   {i}. {cat}: {views:,} views ({pct:.1f}% of total)")
        
        # Language strategy
        insights.append("\n2. LANGUAGE MARKET ANALYSIS")
        insights.append("-" * 80)
        top_languages = self.df.groupby('Language')['Number_of_Views'].sum().nlargest(3)
        for lang, views in top_languages.items():
            pct = (views / self.df['Number_of_Views'].sum()) * 100
            insights.append(f"   - {lang}: {views:,} views ({pct:.1f}% of total)")
        
        # Quality metrics
        insights.append("\n3. CONTENT QUALITY METRICS")
        insights.append("-" * 80)
        high_rated = self.df[self.df['Viewer_Rate'] >= 4.5]
        insights.append(f"   - Films with rating >= 4.5: {len(high_rated)} ({len(high_rated)/len(self.df)*100:.1f}%)")
        insights.append(f"   - Platform average rating: {self.df['Viewer_Rate'].mean():.2f}/10")
        insights.append(f"   - Median rating: {self.df['Viewer_Rate'].median():.2f}/10")
        
        # Recent trends (last 3 months)
        insights.append("\n4. RECENT VIEWING PATTERNS (LAST 3 MONTHS)")
        insights.append("-" * 80)
        recent_3_months = self.df.nlargest(3, 'Viewing_Month_Date')['Viewing_Month'].unique()
        df_recent = self.df[self.df['Viewing_Month'].isin(recent_3_months)]
        
        if len(df_recent) > 0:
            for month in sorted(recent_3_months)[-3:]:
                month_data = df_recent[df_recent['Viewing_Month'] == month]
                insights.append(f"   - {month}: {month_data['Number_of_Views'].sum():,} total views")
        
        # November 2025 specific insights
        insights.append("\n5. NOVEMBER 2025 INSIGHTS")
        insights.append("-" * 80)
        nov_2025_data = self.df[self.df['Viewing_Month'] == '2025-11']
        if len(nov_2025_data) > 0:
            insights.append(f"   - Total views in November: {nov_2025_data['Number_of_Views'].sum():,}")
            insights.append(f"   - Number of films viewed: {len(nov_2025_data)}")
            top_category_nov = nov_2025_data.groupby('Category')['Number_of_Views'].sum().idxmax()
            insights.append(f"   - Most popular category: {top_category_nov}")
        else:
            insights.append("   - No data available for November 2025")
        
        # Content opportunities
        insights.append("\n6. STRATEGIC OPPORTUNITIES FOR DECEMBER 2025")
        insights.append("-" * 80)
        category_counts = self.df['Category'].value_counts()
        lowest_category = category_counts.idxmin()
        insights.append(f"   - Underrepresented category: {lowest_category}")
        insights.append(f"   - Current content volume: {category_counts[lowest_category]} films")
        insights.append(f"   - Opportunity for expansion and differentiation")
        
        # Print and save insights
        for insight in insights:
            print(insight)
        
        with open(f'{self.output_dir}/marketing_insights.txt', 'w', encoding='utf-8') as f:
            f.write("IMovie Marketing Insights - December 2025\n")
            f.write("(Based on data analysis up to November 2025)\n")
            f.write("=" * 80 + "\n")
            for insight in insights:
                f.write(insight + "\n")
        
        print(f"\nInsights saved to '{self.output_dir}/marketing_insights.txt'")
        
    def export_summary_reports(self):
        """Export summary statistics to CSV files for further analysis."""
        print("\n" + "=" * 80)
        print("EXPORTING SUMMARY REPORTS")
        print("=" * 80)
        
        try:
            # Category summary
            category_summary = self.df.groupby('Category').agg({
                'Number_of_Views': ['sum', 'mean', 'count'],
                'Viewer_Rate': 'mean'
            }).round(2)
            category_summary.columns = ['Total_Views', 'Avg_Views_Per_Film', 'Film_Count', 'Avg_Rating']
            category_summary = category_summary.sort_values('Total_Views', ascending=False)
            category_summary.to_csv(f'{self.output_dir}/category_summary.csv')
            print(f"✓ Created: category_summary.csv")
            
            # Monthly summary
            monthly_summary = self.df.groupby('Viewing_Month').agg({
                'Number_of_Views': 'sum',
                'Film_Name': 'count',
                'Viewer_Rate': 'mean'
            }).round(2)
            monthly_summary.columns = ['Total_Views', 'Films_Viewed', 'Avg_Rating']
            monthly_summary = monthly_summary.sort_index()
            monthly_summary.to_csv(f'{self.output_dir}/monthly_summary.csv')
            print(f"✓ Created: monthly_summary.csv")
            
            # Language summary
            language_summary = self.df.groupby('Language').agg({
                'Number_of_Views': ['sum', 'mean'],
                'Viewer_Rate': 'mean',
                'Film_Name': 'count'
            }).round(2)
            language_summary.columns = ['Total_Views', 'Avg_Views_Per_Film', 'Avg_Rating', 'Film_Count']
            language_summary = language_summary.sort_values('Total_Views', ascending=False)
            language_summary.to_csv(f'{self.output_dir}/language_summary.csv')
            print(f"✓ Created: language_summary.csv")
            
            print(f"\nAll summary reports saved to '{self.output_dir}/' directory")
            
        except Exception as e:
            print(f"✗ Error exporting reports: {str(e)}")


def main():
    """Main execution function for the analysis pipeline."""
    print("\n" + "=" * 80)
    print("IMOVIE STREAMING SERVICE ANALYSIS")
    print("December 2025 Marketing Strategy Planning")
    print("Analysis Period: Up to November 2025")
    print("=" * 80)
    
    try:
        # Initialize analyzer
        analyzer = IMovieAnalyzer('Film_Dataset.csv')
        
        # Execute analysis pipeline
        analyzer.exploratory_analysis()
        analyzer.create_visualizations()
        analyzer.generate_insights()
        analyzer.export_summary_reports()
        
        print("\n" + "=" * 80)
        print("ANALYSIS COMPLETED SUCCESSFULLY")
        print("=" * 80)
        print("\nGenerated Outputs:")
        print("  1. Six professional visualization files")
        print("  2. Strategic insights document")
        print("  3. Three CSV summary reports")
        print(f"  All files saved in 'visualizations/' directory")
        print("\nData Coverage:")
        print("  - Analysis includes data up to November 2025")
        print("  - December 2025 data excluded (future period)")
        print("\nRecommended Next Steps:")
        print("  - Review visualization outputs for presentation")
        print("  - Analyze summary reports for detailed metrics")
        print("  - Use insights for December 2025 marketing strategy")
        print("=" * 80 + "\n")
        
    except FileNotFoundError:
        print("\nERROR: Film_Dataset.csv not found in current directory")
        print("Please ensure the dataset file is in the same directory as this script")
    except Exception as e:
        print(f"\nERROR: An unexpected error occurred: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()