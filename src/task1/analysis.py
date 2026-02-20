import pandas as pd
import json

df_trans = pd.read_excel('src/transactions_data.xlsx')
with open('src/clients_data.json', 'r', encoding='utf-8') as f:
    clients = json.load(f)
df_clients = pd.DataFrame(clients)

# чистка невалидных данных
df_trans = df_trans.dropna(subset='client_id')
df_clients = df_clients.dropna(subset='id')
df_trans = df_trans[df_trans['transaction_date'] != "INVALID_DATE"]
df_trans = df_trans[df_trans['city'] != "Неизвестный город"]
df_trans = df_trans[df_trans['payment_method'] != "Неизвестно"]
df_trans['transaction_date'] = pd.to_datetime(df_trans['transaction_date'])
df_clients = df_clients[df_clients['age'] >= 0]
df_clients = df_clients[df_clients['age'] <= 120]
df_clients = df_clients[df_clients['net_worth'] >= 0]
df_clients = df_clients[df_clients['gender'].isin(['Мужчина', 'Женщина'])]


df_merged = df_trans.merge(df_clients, left_on='client_id', right_on='id', how='inner')

bins = [-float('inf'), 100000, 1000000, float('inf')]
labels = ['Низкий капитал', 'Средний капитал', 'Высокий капитал']
df_merged['capital_level'] = pd.cut(df_merged['net_worth'], bins=bins, labels=labels)

# Сколько принесла каждая категория
revenue_by_capital = df_merged.groupby('capital_level')['amount'].sum()
print(f"Доход по категориям:\n {revenue_by_capital}\n")

# топ-5 наиболее популярных услуг по количеству заказов
top_services = df_merged.groupby('service')['transaction_id'].count().sort_values(ascending=False).head(5)
print(f"Топ-5 наиболее популярных:\n {top_services}\n")

# Средняя сумма транзакций по каждому городу
city_amount = df_merged.groupby('city')['amount'].mean().sort_values(ascending=False)
print(f"Средняя сумма транзакций по каждому городу:\n {city_amount}\n")

# Услуга с наибольшей выручкой (по сумме amount)
service_revenue = df_merged.groupby('service')['amount'].sum().sort_values(ascending=False)
top_service = service_revenue.head(1)
print(f"Услуга с наибольшей выручкой:\n {top_service.index[0]}")
print(f"Сумма: {top_service.values[0]:,.2f}\n")

# Процент транзакций по способам оплаты
total = df_merged['transaction_id'].count()
payment_counts = df_merged['payment_method'].value_counts()
payment_percent = (payment_counts / total * 100).round(2)
print("Процент транзакций по способам оплаты:")
print(payment_percent)

# Выручка за последний месяц (по сумме amount)
last_date = df_merged['transaction_date'].max()

last_year = last_date.year
last_month = last_date.month

last_month_data = df_merged[
    (df_merged['transaction_date'].dt.year == last_year) &
    (df_merged['transaction_date'].dt.month == last_month)
]

last_month_revenue = last_month_data['amount'].sum()
print(f"Последний месяц: {last_year}-{last_month:02d}")
print(f"Выручка за последний месяц: {last_month_revenue:,.2f}\n")

print(f"Всего строк после очистки: {len(df_merged)}")
