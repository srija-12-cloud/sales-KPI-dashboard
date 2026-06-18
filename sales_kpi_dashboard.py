import pandas as pd

def generate_sales_kpi_dashboard(data_path):
    # Load raw sales data
    df = pd.read_csv(data_path)
    
    # 1. Calculate Core Sales KPIs
    total_revenue = df['revenue'].sum()
    total_orders = df['order_id'].nunique()
    
    # Avoid division by zero
    average_order_value = total_revenue / total_orders if total_orders > 0 else 0
    
    # 2. Calculate Regional Sales Performance
    regional_sales = df.groupby('region')['revenue'].sum().reset_index()
    regional_sales = regional_sales.sort_values(by='revenue', ascending=False)
    
    # 3. Output the text-based KPI Dashboard
    print("="*40)
    print("       SALES KPI DASHBOARD")
    print("="*40)
    print(f"Total Revenue:         ${total_revenue:,.2f}")
    print(f"Total Orders:          {total_orders}")
    print(f"Average Order Value:   ${average_order_value:,.2f}")
    print("-" * 40)
    print("Regional Sales Breakdown:")
    print(regional_sales.to_string(index=False))
    print("="*40)
    
    return total_revenue, total_orders, average_order_value, regional_sales

# This script processes a CSV of sales to output a clean dashboard of Key Performance Indicators.