
import pandas as pd
from datetime import datetime
customer = pd.read_csv('/Users/ishwarjangid/customer-purchase-analysis/data/raw/customers.csv')
###print(customer.head()) 

order = pd.read_csv('/Users/ishwarjangid/data/raw/orders.csv')
###print(order.head())

product = pd.read_csv('/Users/ishwarjangid/data/raw/products.csv')
###print(product.head())  

customer_cleaned = customer.dropna()
order_cleaned = order.dropna()
product_cleaned = product.dropna()
###print(customer_cleaned.head())

#print(customer.isnull(). sum())
#print(order.isnull(). sum())
#print(product.isnull(). sum())

customer_cleaned['age'] = pd.to_numeric(customer_cleaned['age'], errors='coerce')

 
# Convert to string

customer_cleaned['name'] = customer_cleaned['name'].astype(str)

customer_cleaned['location'] = customer_cleaned['location'].astype(str)

customer_cleaned ['signup_date'] = pd.to_datetime(customer_cleaned['signup_date'], errors='coerce')
#print(customer_cleaned.head())

# order_cleaned ['order_date,'] = pd.to_datetime(order_cleaned['order_date'], errors='coerce')
#print(order_cleaned.head())


product_cleaned['price'] = pd.to_numeric(product_cleaned['price'], errors='coerce')
#print(product_cleaned.head())

# remove duplicates 

#Check 
#customer_cleaned = customer_cleaned[customer_cleaned.duplicated()]
#print(customer_cleaned.head())

# remove duplicates 

#customer_cleaned = customer_cleaned.drop_duplicates().reset_index(drop=True)
# print(customer_cleaned)

#order_cleaned = order_cleaned[order_cleaned.duplicated()]
# print(order_cleaned)

#order_cleaned = order_cleaned.drop_duplicates().reset_index(drop=True)
# print(order_cleaned)

# product_cleaned = product_cleaned[product_cleaned.duplicated()]
# print(Product_cleaned)


product_cleaned = product_cleaned.drop_duplicates().reset_index(drop=True)
#print(product_cleaned)   

# create dictionary 
customer_dictionary = pd.DataFrame({
    'column': customer_cleaned.columns, 
    'DataType': customer_cleaned.dtypes.astype(str), 
    'non-nullcount': customer_cleaned.notnull().sum(),
    'uniquevalues': customer_cleaned.nunique(),
    })
#print(customer_dictionary)

order_dictionary = pd.DataFrame({'column': order_cleaned.columns, 'DataType': order_cleaned.dtypes.astype(str), 'non-nullcount': order_cleaned.notnull().sum(),'uniquevalues': order_cleaned.nunique()})
print(order_dictionary)


product_dictionary = pd.DataFrame({'column': product_cleaned.columns, 'DataType': product_cleaned.dtypes.astype(str), 'non-nullcount': product_cleaned.notnull().sum(),'uniquevalues': product_cleaned.nunique()})
print(product_dictionary)
### basic summary statistices

# print(customer_cleaned.shape[0])
#print(customer_cleaned.shape[1])
 
#print(customer_cleaned.info())

# print(customer_cleaned.describe())

# print(customer_cleaned.isnull().sum())

print(order_cleaned.shape[0])
print(order_cleaned.shape[1])

print(order_cleaned.info())

print(order_cleaned.describe())

print(order_cleaned.isnull().sum())
print(customer_cleaned.head())
print(order_cleaned.head())
print(product_cleaned.head())
#customer_cleaned.to_csv('customer_cleaned', index = False)
print('done')

product_cleaned.to_csv('product_cleaned', index = False, encoding= 'utf-8')
print('done')































 


