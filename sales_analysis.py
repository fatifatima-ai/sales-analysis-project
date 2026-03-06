# ============================================
# COMPLETE SALES ANALYSIS PROJECT
# All-in-One Python Script - FIXED FOR YOUR DATA
# ============================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# ============================================
# PART 4.2: LOAD AND CLEAN DATA
# ============================================

print("\n" + "="*60)
print("STEP 1: LOADING AND CLEANING DATA")
print("="*60)

# Load the data
df = pd.read_csv('sales_data.csv')
print("✅ Data loaded successfully!")

print("\n--- FIRST 5 ROWS ---")
print(df.head())

print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

# ============================================
# RENAME COLUMNS TO MATCH YOUR DATA
# ============================================

print("\n--- RENAMING COLUMNS FOR ANALYSIS ---")

# Your actual column names
df.rename(columns={
    'Store': 'store_id',
    'Date': 'order_date',
    'Weekly_Sales': 'sales_amount',
    'Holiday_Flag': 'is_holiday',
    'Temperature': 'temperature',
    'Fuel_Price': 'fuel_price',
    'CPI': 'cpi',
    'Unemployment': 'unemployment_rate'
}, inplace=True)

print("✅ Columns renamed successfully!")
print(f"New column names: {df.columns.tolist()}")

# ============================================
# CHECK MISSING DATA
# ============================================

print("\n--- CHECKING MISSING DATA ---")
print(df.isnull().sum())

# No missing data in your dataset, so skip dropna

# ============================================
# CONVERT DATA TYPES
# ============================================

print("\n--- CONVERTING DATA TYPES ---")

# Convert Date to datetime
df['order_date'] = pd.to_datetime(df['order_date'], format='%d-%m-%Y')
print("✅ Converted order_date to datetime")

# ============================================
# CREATE NEW COLUMNS FOR ANALYSIS
# ============================================

print("\n--- CREATING ANALYSIS COLUMNS ---")

# Create time-based columns
df['month'] = df['order_date'].dt.month
df['year'] = df['order_date'].dt.year
df['month_year'] = df['order_date'].dt.to_period('M')
df['month_name'] = df['order_date'].dt.strftime('%b')
df['quarter'] = df['order_date'].dt.quarter
df['week'] = df['order_date'].dt.isocalendar().week

print("✅ Created time-based columns")
print(f"\n✅ Final dataset shape: {df.shape[0]} rows, {df.shape[1]} columns")
print(f"📅 Date range: {df['order_date'].min()} to {df['order_date'].max()}")

# ============================================
# PART 4.3: CALCULATE BASIC KPIs
# ============================================

print("\n" + "="*60)
print("STEP 2: KEY PERFORMANCE INDICATORS (KPIs)")
print("="*60)

# 1. TOTAL REVENUE
total_revenue = df['sales_amount'].sum()
print(f"\n💰 TOTAL REVENUE: ${total_revenue:,.2f}")

# 2. TOTAL STORES
total_stores = df['store_id'].nunique()
print(f"🏬 TOTAL STORES: {total_stores}")

# 3. AVERAGE WEEKLY SALES PER STORE
avg_weekly_sales = df.groupby('store_id')['sales_amount'].mean().mean()
print(f"📊 AVG WEEKLY SALES PER STORE: ${avg_weekly_sales:,.2f}")

# 4. TOTAL WEEKS OF DATA
total_weeks = df['week'].nunique()
print(f"📅 TOTAL WEEKS: {total_weeks}")

# 5. SALES DURING HOLIDAYS VS NON-HOLIDAYS
holiday_sales = df[df['is_holiday'] == 1]['sales_amount'].mean()
non_holiday_sales = df[df['is_holiday'] == 0]['sales_amount'].mean()
print(f"🎉 AVG SALES (Holiday weeks): ${holiday_sales:,.2f}")
print(f"📆 AVG SALES (Non-holiday weeks): ${non_holiday_sales:,.2f}")
print(f"📈 Holiday weeks are {((holiday_sales/non_holiday_sales - 1)*100):.1f}% higher")

# ============================================
# PART 4.4: TOP PERFORMING STORES
# ============================================

print("\n" + "="*60)
print("STEP 3: TOP PERFORMING STORES")
print("="*60)

# Top 10 stores by total sales
top_stores = df.groupby('store_id')['sales_amount'].sum().reset_index()
top_stores = top_stores.sort_values('sales_amount', ascending=False).head(10)
top_stores['sales_amount'] = top_stores['sales_amount'] / 1_000_000  # Convert to millions

print("\n🏆 TOP 10 STORES BY TOTAL SALES (in millions):")
for i, row in top_stores.iterrows():
    print(f"   Store {int(row['store_id'])}: ${row['sales_amount']:.2f}M")

# Create bar chart
plt.figure(figsize=(12, 6))
plt.bar(range(len(top_stores)), top_stores['sales_amount'])
plt.xlabel('Store ID')
plt.ylabel('Total Sales (Millions $)')
plt.title('Top 10 Stores by Total Sales')
plt.xticks(range(len(top_stores)), [f"Store {int(x)}" for x in top_stores['store_id']])
plt.tight_layout()
plt.savefig('top_stores_chart.png', dpi=300)
plt.show()

# ============================================
# PART 4.5: SEASONALITY ANALYSIS
# ============================================

print("\n" + "="*60)
print("STEP 4: SEASONALITY ANALYSIS")
print("="*60)

# Monthly sales trend
monthly_sales = df.groupby('month')['sales_amount'].mean().reset_index()
month_names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
               'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
monthly_sales['month_name'] = monthly_sales['month'].map(lambda x: month_names[x-1])

print("\n📅 AVERAGE MONTHLY SALES:")
for i, row in monthly_sales.iterrows():
    print(f"   {row['month_name']}: ${row['sales_amount']:,.2f}")

# Find best and worst months
best_month = monthly_sales.loc[monthly_sales['sales_amount'].idxmax()]
worst_month = monthly_sales.loc[monthly_sales['sales_amount'].idxmin()]

print(f"\n🌟 BEST MONTH: {best_month['month_name']} (${best_month['sales_amount']:,.2f})")
print(f"📉 WORST MONTH: {worst_month['month_name']} (${worst_month['sales_amount']:,.2f})")

# Create line chart
plt.figure(figsize=(12, 6))
plt.plot(monthly_sales['month_name'], monthly_sales['sales_amount']/1_000_000, 
         marker='o', linewidth=2, markersize=8)
plt.xlabel('Month')
plt.ylabel('Average Sales (Millions $)')
plt.title('Average Monthly Sales Trend')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('monthly_trend_chart.png', dpi=300)
plt.show()

# Quarterly analysis
quarterly_sales = df.groupby('quarter')['sales_amount'].mean().reset_index()
print("\n📊 QUARTERLY AVERAGE SALES:")
for i, row in quarterly_sales.iterrows():
    print(f"   Q{int(row['quarter'])}: ${row['sales_amount']:,.2f}")

# ============================================
# PART 4.6: HOLIDAY IMPACT ANALYSIS
# ============================================

print("\n" + "="*60)
print("STEP 5: HOLIDAY IMPACT ANALYSIS")
print("="*60)

# Compare holiday vs non-holiday sales
holiday_comparison = df.groupby('is_holiday')['sales_amount'].agg(['mean', 'sum']).reset_index()
holiday_comparison['is_holiday'] = holiday_comparison['is_holiday'].map({0: 'Non-Holiday', 1: 'Holiday'})

print("\n🎯 HOLIDAY VS NON-HOLIDAY SALES:")
print(holiday_comparison.to_string(index=False))

# Create bar chart
plt.figure(figsize=(8, 6))
plt.bar(holiday_comparison['is_holiday'], holiday_comparison['mean']/1_000_000)
plt.xlabel('Week Type')
plt.ylabel('Average Sales (Millions $)')
plt.title('Holiday vs Non-Holiday Sales Comparison')
plt.tight_layout()
plt.savefig('holiday_comparison_chart.png', dpi=300)
plt.show()

# ============================================
# PART 4.7: STORE PERFORMANCE DISTRIBUTION
# ============================================

print("\n" + "="*60)
print("STEP 6: STORE PERFORMANCE DISTRIBUTION")
print("="*60)

# Calculate average sales per store
store_avg = df.groupby('store_id')['sales_amount'].mean().reset_index()
store_avg.columns = ['store_id', 'avg_sales']

print("\n📊 STORE PERFORMANCE SUMMARY:")
print(f"   Highest avg store: ${store_avg['avg_sales'].max():,.2f}")
print(f"   Lowest avg store: ${store_avg['avg_sales'].min():,.2f}")
print(f"   Average across stores: ${store_avg['avg_sales'].mean():,.2f}")
print(f"   Standard deviation: ${store_avg['avg_sales'].std():,.2f}")

# Create histogram
plt.figure(figsize=(10, 6))
plt.hist(store_avg['avg_sales']/1_000_000, bins=20, edgecolor='black')
plt.xlabel('Average Weekly Sales (Millions $)')
plt.ylabel('Number of Stores')
plt.title('Distribution of Store Performance')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('store_distribution_chart.png', dpi=300)
plt.show()

# ============================================
# PART 4.8: YEAR OVER YEAR COMPARISON
# ============================================

print("\n" + "="*60)
print("STEP 7: YEAR OVER YEAR COMPARISON")
print("="*60)

# Get unique years
years = df['year'].unique()
if len(years) > 1:
    yearly_sales = df.groupby('year')['sales_amount'].mean().reset_index()
    print("\n📈 YEARLY AVERAGE SALES:")
    for i, row in yearly_sales.iterrows():
        print(f"   {int(row['year'])}: ${row['sales_amount']:,.2f}")
    
    # Calculate growth if we have multiple years
    if len(yearly_sales) > 1:
        growth = ((yearly_sales.iloc[-1]['sales_amount'] / yearly_sales.iloc[-2]['sales_amount']) - 1) * 100
        print(f"\n📊 Year-over-year growth: {growth:.1f}%")

# ============================================
# PART 4.9: CREATE ONE-PAGE SUMMARY
# ============================================

print("\n" + "="*60)
print("STEP 8: CREATING ONE-PAGE SUMMARY DASHBOARD")
print("="*60)

# Create a figure with multiple subplots
fig = plt.figure(figsize=(20, 12))

# Add title
plt.suptitle('WALMART SALES ANALYSIS DASHBOARD', fontsize=20, fontweight='bold', y=0.98)

# 1. KPI Cards (top row)
plt.figtext(0.1, 0.92, f"💰 Total Revenue\n${total_revenue/1e9:.2f}B", 
            fontsize=14, ha='center', bbox=dict(facecolor='lightblue', alpha=0.5, boxstyle='round,pad=0.5'))
plt.figtext(0.3, 0.92, f"🏬 Total Stores\n{total_stores}", 
            fontsize=14, ha='center', bbox=dict(facecolor='lightgreen', alpha=0.5, boxstyle='round,pad=0.5'))
plt.figtext(0.5, 0.92, f"📊 Avg Weekly Sales\n${avg_weekly_sales/1e6:.2f}M", 
            fontsize=14, ha='center', bbox=dict(facecolor='lightcoral', alpha=0.5, boxstyle='round,pad=0.5'))
plt.figtext(0.7, 0.92, f"🎉 Holiday Lift\n{((holiday_sales/non_holiday_sales-1)*100):.1f}%", 
            fontsize=14, ha='center', bbox=dict(facecolor='lightyellow', alpha=0.5, boxstyle='round,pad=0.5'))
plt.figtext(0.9, 0.92, f"📅 Best Month\n{best_month['month_name']}", 
            fontsize=14, ha='center', bbox=dict(facecolor='lightpink', alpha=0.5, boxstyle='round,pad=0.5'))

# 2. Top Stores (subplot 1)
ax1 = plt.subplot(2, 3, 4)
ax1.bar(range(len(top_stores.head(5))), top_stores.head(5)['sales_amount'])
ax1.set_xlabel('Store ID')
ax1.set_ylabel('Total Sales (Millions $)')
ax1.set_title('Top 5 Stores')
ax1.set_xticks(range(len(top_stores.head(5))))
ax1.set_xticklabels([f"Store {int(x)}" for x in top_stores.head(5)['store_id']])

# 3. Monthly Trend (subplot 2)
ax2 = plt.subplot(2, 3, 5)
ax2.plot(monthly_sales['month_name'], monthly_sales['sales_amount']/1_000_000, 
         marker='o', linewidth=2)
ax2.set_xlabel('Month')
ax2.set_ylabel('Sales (Millions $)')
ax2.set_title('Monthly Sales Trend')
ax2.grid(True, alpha=0.3)
plt.setp(ax2.xaxis.get_majorticklabels(), rotation=45)

# 4. Holiday Impact (subplot 3)
ax3 = plt.subplot(2, 3, 6)
ax3.bar(holiday_comparison['is_holiday'], holiday_comparison['mean']/1_000_000)
ax3.set_xlabel('Week Type')
ax3.set_ylabel('Avg Sales (Millions $)')
ax3.set_title('Holiday Impact on Sales')

# 5. Store Distribution (subplot 4)
ax4 = plt.subplot(2, 3, 1)
ax4.hist(store_avg['avg_sales']/1_000_000, bins=15, edgecolor='black')
ax4.set_xlabel('Avg Weekly Sales (Millions $)')
ax4.set_ylabel('Number of Stores')
ax4.set_title('Store Performance Distribution')

# 6. Quarterly Performance (subplot 5)
ax5 = plt.subplot(2, 3, 2)
ax5.bar([f'Q{int(q)}' for q in quarterly_sales['quarter']], 
        quarterly_sales['sales_amount']/1_000_000)
ax5.set_xlabel('Quarter')
ax5.set_ylabel('Avg Sales (Millions $)')
ax5.set_title('Quarterly Performance')

# 7. Key Stats Table (subplot 6)
ax6 = plt.subplot(2, 3, 3)
ax6.axis('tight')
ax6.axis('off')
stats_data = [
    ['Metric', 'Value'],
    ['Total Revenue', f'${total_revenue/1e9:.2f}B'],
    ['Total Stores', f'{total_stores}'],
    ['Data Weeks', f'{total_weeks}'],
    ['Best Month', best_month['month_name']],
    ['Holiday Lift', f'{((holiday_sales/non_holiday_sales-1)*100):.1f}%']
]
table = ax6.table(cellText=stats_data, loc='center', cellLoc='left')
table.auto_set_font_size(False)
table.set_fontsize(10)
table.scale(1, 1.5)
ax6.set_title('Key Statistics', pad=20)

plt.tight_layout(rect=[0, 0, 1, 0.90])
plt.savefig('one_page_summary.png', dpi=300, bbox_inches='tight')
plt.show()

# ============================================
# SAVE SUMMARY TO CSV
# ============================================

print("\n" + "="*60)
print("STEP 9: SAVING SUMMARY REPORT")
print("="*60)

# Create summary dataframe
summary_data = {
    'Metric': [
        'Total Revenue (Billions)',
        'Number of Stores',
        'Average Weekly Sales per Store',
        'Total Weeks of Data',
        'Best Month',
        'Worst Month',
        'Holiday Week Avg Sales',
        'Non-Holiday Week Avg Sales',
        'Holiday Sales Lift (%)',
        'Highest Avg Store Sales',
        'Lowest Avg Store Sales'
    ],
    'Value': [
        f'${total_revenue/1e9:.2f}B',
        str(total_stores),
        f'${avg_weekly_sales:,.2f}',
        str(total_weeks),
        best_month['month_name'],
        worst_month['month_name'],
        f'${holiday_sales:,.2f}',
        f'${non_holiday_sales:,.2f}',
        f'{((holiday_sales/non_holiday_sales-1)*100):.1f}%',
        f'${store_avg["avg_sales"].max():,.2f}',
        f'${store_avg["avg_sales"].min():,.2f}'
    ]
}

summary_df = pd.DataFrame(summary_data)
summary_df.to_csv('sales_analysis_summary.csv', index=False)
print("✅ Summary saved to 'sales_analysis_summary.csv'")

print("\n" + "="*60)
print("✅ ANALYSIS COMPLETE!")
print("="*60)
print("\nFiles created:")
print("   1. top_stores_chart.png")
print("   2. monthly_trend_chart.png")
print("   3. holiday_comparison_chart.png")
print("   4. store_distribution_chart.png")
print("   5. one_page_summary.png")
print("   6. sales_analysis_summary.csv")
