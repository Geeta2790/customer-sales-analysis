import pandas as pd
from datetime import datetime
customer = pd.read_csv('/Users/ishwarjangid/customer-purchase-analysis/data/raw/customers.csv')

order = pd.read_csv('/Users/ishwarjangid/customer-purchase-analysis/data/raw/orders.csv')

product = pd.read_csv('/Users/ishwarjangid/customer-purchase-analysis/data/raw/products.csv')

top_customers = (
    order.groupby("customer_id", as_index= False)["total_amount"]
      .sum()
      .sort_values(by="total_amount", ascending=False)
      .head(10)
)

top_customers = top_customers.merge(customer[['customer_id', 'name']],on = 'customer_id')
#print(top_customers)

#order['revenue']= order['total_amount']
#print(revenue)
top_categories = (
    order
    .merge(product[['product_id','category']], on='product_id')
    .groupby('category')['total_amount'].sum()
    .sort_values(ascending=False)
    .reset_index()
)

#print(top_categories.head(1))   # top 10 categories


customer_order_counts = order.groupby("customer_id")["order_id"].count()
repeat_customers = (customer_order_counts > 1).sum()
total_customers = customer_order_counts.count()
repeat_purchase_rate = round(repeat_customers / total_customers*100, 2)
#print(repeat_purchase_rate)


# average order value (AOV) trend

order["month"] =  pd.to_datetime(order["order_date"]).dt.to_period("M")

Average_trend =(order.groupby('month') ['total_amount'].mean().reset_index())

# print(Average_trend) 

# most revenue generates by Region 

region_revenue = (
    order
    .merge(customer[['customer_id','location']], on='customer_id')
    .groupby('location')['total_amount'].sum()
    .sort_values(ascending=False)
    .reset_index())
#(region_revenue.head()             )


#Segment customers with RFM analysis

order['order_date'] = pd.to_datetime(order['order_date'])

rfm = order['order_date'].max()+ pd.Timedelta(days=1)
rfm_analysis = order.groupby('customer_id').agg({
    'order_date': lambda x: (rfm-x.max()).days,
    'order_id': 'count',
    'total_amount': 'sum'}).reset_index()
rfm.columns = ['customer_id','recency','frequency','monetory']
print(rfm_analysis.head())
