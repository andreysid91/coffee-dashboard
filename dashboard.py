import json
import streamlit as st
import pandas as pd
import plotly.express as px

# Загружаем данные
with open('sales.json', 'r', encoding='utf-8') as f:
    sales_data = json.load(f)

# Преобразуем в pandas DataFrame
df = pd.DataFrame(sales_data)

# Создаем дашборд
st.title('☕ Дашборд кофейни Green House')

# Метрики
col1, col2, col3 = st.columns(3)
with col1:
    st.metric('Всего продаж', len(df))
with col2:
    st.metric('Общая выручка', f"{df['revenue'].sum():,} ₽")
with col3:
    st.metric('Средний чек', f"{df['revenue'].mean():,.0f} ₽")

# График
fig = px.bar(df, x='drink', y='quantity', title='Продажи по напиткам')
st.plotly_chart(fig)

# Таблица
st.subheader('Детальные данные')
st.dataframe(df)