# ==============================
# IMPORT LIBRARY
# ==============================
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import datetime as dt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# ==============================
# LOAD DATA
# ==============================
df = pd.read_csv('data_praktikum_analisis_data.csv')

# ==============================
# CEK & NORMALISASI KOLOM
# ==============================
df.columns = df.columns.str.strip().str.replace(" ", "_")
print("KOLOM DATASET:")
print(df.columns)

# ==============================
# DATA CLEANING
# ==============================
df = df[df['Price_Per_Unit'] > 0]
df['Order_Date'] = pd.to_datetime(df['Order_Date'])

# ==============================
# 1. UNDERPERFORMER PRODUCT
# ==============================
avg_price = df['Price_Per_Unit'].mean()

kolom_produk = None
for col in df.columns:
    if 'product' in col.lower():
        kolom_produk = col

if kolom_produk is None:
    raise Exception("Kolom produk tidak ditemukan!")

produk = df.groupby(kolom_produk).agg({
    'Price_Per_Unit': 'mean',
    'Quantity': 'sum'
}).reset_index()

underperformer = produk[
    (produk['Price_Per_Unit'] > avg_price)
].sort_values('Quantity').head(10)

# SCATTER PLOT
plt.figure(figsize=(8,5))
plt.scatter(produk['Price_Per_Unit'], produk['Quantity'])
plt.xlabel('Price_Per_Unit')
plt.ylabel('Quantity')
plt.title('Scatter Plot Price vs Quantity')
plt.show()

print("=== PRODUK UNDERPERFORMER ===")
print(underperformer)

# ==============================
# 2. RFM ANALYSIS
# ==============================
snapshot_date = df['Order_Date'].max() + dt.timedelta(days=1)

rfm = df.groupby('CustomerID').agg({
    'Order_Date': lambda x: (snapshot_date - x.max()).days,
    'Order_ID': 'count',
    'Total_Sales': 'sum'
})

rfm.columns = ['Recency', 'Frequency', 'Monetary']

rfm['R_Score'] = pd.qcut(rfm['Recency'], 5, labels=[5,4,3,2,1])
rfm['F_Score'] = pd.qcut(rfm['Frequency'].rank(method='first'), 5, labels=[1,2,3,4,5])
rfm['M_Score'] = pd.qcut(rfm['Monetary'], 5, labels=[1,2,3,4,5])

rfm['RFM_Group'] = rfm['R_Score'].astype(str) + rfm['F_Score'].astype(str) + rfm['M_Score'].astype(str)

print("\n=== RFM ANALYSIS ===")
print(rfm.head())

# 🔥 TAMBAHAN: HEATMAP RFM
plt.figure(figsize=(6,4))
sns.heatmap(rfm[['Recency','Frequency','Monetary']].corr(), annot=True)
plt.title('Heatmap RFM')
plt.show()

# ==============================
# 3. ANALISIS KONTRIBUSI KATEGORI
# ==============================
kategori = df.groupby('Product_Category').agg({
    'Total_Sales': 'sum',
    'Ad_Budget': 'sum'
}).reset_index()

kategori['Efisiensi'] = kategori['Total_Sales'] / kategori['Ad_Budget']
kategori = kategori.sort_values('Efisiensi')

plt.figure(figsize=(8,5))
plt.barh(kategori['Product_Category'], kategori['Efisiensi'])
plt.xlabel('Efisiensi (Sales / Ad_Budget)')
plt.ylabel('Category')
plt.title('Efisiensi Kategori Produk')
plt.show()

# ==============================
# 4. UJI HIPOTESIS
# ==============================
median_ads = df['Ad_Budget'].median()

high_ads = df[df['Ad_Budget'] > median_ads]
low_ads = df[df['Ad_Budget'] <= median_ads]

print("\n=== UJI HIPOTESIS ===")
print("Rata-rata Sales Iklan Tinggi:", high_ads['Total_Sales'].mean())
print("Rata-rata Sales Iklan Rendah:", low_ads['Total_Sales'].mean())

# 🔥 TAMBAHAN: BAR CHART HIPOTESIS
plt.figure(figsize=(6,4))
plt.bar(['Iklan Tinggi', 'Iklan Rendah'],
        [high_ads['Total_Sales'].mean(), low_ads['Total_Sales'].mean()])
plt.title('Perbandingan Sales Berdasarkan Iklan')
plt.ylabel('Rata-rata Total Sales')
plt.show()

# ==============================
# 5. REGRESI LINEAR
# ==============================
X = df[['Ad_Budget']]
y = df['Total_Sales']

df_clean = pd.concat([X, y], axis=1).dropna()
X = df_clean[['Ad_Budget']]
y = df_clean['Total_Sales']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)

print("\n=== REGRESI LINEAR ===")
print(f"Koefisien Iklan: {model.coef_[0]}")
print(f"Akurasi Model (R2 Score): {model.score(X_test, y_test)}")

# 🔥 TAMBAHAN: GRAFIK REGRESI
plt.figure(figsize=(6,4))
plt.scatter(X, y)
plt.plot(X, model.predict(X))
plt.xlabel('Ad_Budget')
plt.ylabel('Total_Sales')
plt.title('Regresi Linear: Ad_Budget vs Sales')
plt.show()