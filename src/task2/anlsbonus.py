import sys
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(os.path.dirname(current_dir))
sys.path.append(project_root)

import matplotlib.pyplot as plt
import seaborn as sns

from src.task1.analysis import df_merged

# Распределение сумм транзакций
plt.figure(figsize=(10, 5))
sns.histplot(df_merged['amount'], bins=50, kde=True)
plt.title('Распределение сумм транзакций')
plt.xlabel('Сумма')
plt.ylabel('Частота')
plt.savefig('sum_transactions.png', dpi=300, bbox_inches='tight')
plt.show()

# Диаграмма выручки по услугам
service_revenue = df_merged.groupby('service')['amount'].sum().sort_values(ascending=False)
plt.figure(figsize=(12, 6))
service_revenue.plot(kind='bar')
plt.title('Выручка по услугам')
plt.xlabel('Услуга')
plt.ylabel('Сумма выручки')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('chart_for_services.png', dpi=300, bbox_inches='tight')
plt.show()

# График зависимости средней суммы транзакции от возраста
age_avg = df_merged.groupby('age')['amount'].mean().reset_index()
plt.figure(figsize=(12, 6))
sns.scatterplot(data=age_avg, x='age', y='amount')
plt.title('Средняя сумма транзакции по возрасту')
plt.xlabel('Возраст')
plt.ylabel('Средняя сумма')
plt.savefig('sum_age.png', dpi=300, bbox_inches='tight')
plt.show()
