import streamlit as st
import pandas as pd

# Configuração da página do Dashboard
st.set_page_config(page_title="Dashboard Industrial - OEE", layout="wide")

st.title("🏭 Dashboard de Performance Industrial")
st.markdown("Painel de monitoramento de metas e eficiência operacional em tempo real.")

# Barra lateral (Sidebar) para inserir os dados do turno
st.sidebar.header("⚙️ Parâmetros do Turno")
meta_producao = st.sidebar.number_input("Meta de Produção (un)", value=1000, min_value=1)
producao_real = st.sidebar.number_input("Produção Realizada (un)", value=850, min_value=0)

tempo_total = st.sidebar.number_input("Tempo Total Disponível (min)", value=480, min_value=1)
tempo_parada = st.sidebar.number_input("Tempo de Parada (min)", value=40, min_value=0)

# Lógica de cálculo blindada contra erros
try:
    atingimento = (producao_real / meta_producao) * 100
except ZeroDivisionError:
    atingimento = 0.0

try:
    tempo_operando = tempo_total - tempo_parada
    if tempo_operando < 0:
        tempo_operando = 0
    disponibilidade = (tempo_operando / tempo_total) * 100
except ZeroDivisionError:
    disponibilidade = 0.0

# Exibição dos indicadores em colunas na tela principal
col1, col2, col3 = st.columns(3)
col1.metric("Atingimento da Meta", f"{atingimento:.1f}%")
col2.metric("Disponibilidade", f"{disponibilidade:.1f}%")

# Lógica de status visual
if atingimento >= 100:
    col3.metric("Status", "🟢 Meta Batida")
elif atingimento >= 85:
    col3.metric("Status", "🟡 Atenção (Abaixo da Meta)")
else:
    col3.metric("Status", "🔴 Crítico")

# Seção de Gráficos
st.subheader("📊 Comparativo: Meta vs Realizado")
df = pd.DataFrame({
    'Categoria': ['Meta', 'Realizado'],
    'Quantidade': [meta_producao, producao_real]
})
st.bar_chart(df.set_index('Categoria'))