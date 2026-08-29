import pandas as pd
import streamlit as st

# Configuração inicial da página
st.set_page_config(page_title="Dashboard Industrial - OEE", layout="wide")

st.title("📊 Painel de Desempenho Industrial")

try:
    # 1. Leitura dos dados
    df = pd.read_csv("producao.csv", encoding="latin1", sep=";")

    # 2. Tratamento de segurança: Garante que as colunas são numéricas (evita erros de soma)
    df['Meta (un)'] = pd.to_numeric(df['Meta (un)'], errors='coerce').fillna(0)
    df['Realizado (un)'] = pd.to_numeric(df['Realizado (un)'], errors='coerce').fillna(0)
    df['Parada (min)'] = pd.to_numeric(df['Parada (min)'], errors='coerce').fillna(0)

    # 3. Cálculos de Métricas Gerais
    total_meta = df['Meta (un)'].sum()
    total_realizado = df['Realizado (un)'].sum()
    total_parada = df['Parada (min)'].sum()
    
    # Cálculo de Eficiência (protegido contra divisão por zero)
    if total_meta > 0:
        eficiencia = (total_realizado / total_meta) * 100
    else:
        eficiencia = 0

    # ==========================================
    # INTERFACE DO DASHBOARD
    # ==========================================
    
    # --- Cartões de Resumo (Métricas) ---
    st.subheader("🎯 Resumo de Desempenho")
    
    # Cria 4 colunas para alinhar os cartões lado a lado
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Meta Total (un)", f"{int(total_meta)}")
    with col2:
        # Mostra o realizado e a diferença para a meta
        diferenca = int(total_realizado - total_meta)
        st.metric("Total Realizado (un)", f"{int(total_realizado)}", delta=f"{diferenca}")
    with col3:
        st.metric("Eficiência Geral", f"{eficiencia:.1f}%")
    with col4:
        # delta_color="inverse" deixa vermelho se o tempo de parada aumentar (pois parada é ruim)
        st.metric("Tempo de Parada (min)", f"{int(total_parada)}", delta_color="inverse")

    st.divider() # Linha horizontal para organizar o visual

    # --- Gráficos ---
    st.subheader("📈 Análise Visual")
    
    # Cria 2 colunas para os gráficos
    col_graf1, col_graf2 = st.columns(2)

    with col_graf1:
        st.markdown("**Produção: Meta vs Realizado por Turno**")
        # Agrupa os dados por turno
        df_turno = df.groupby('Turno')[['Meta (un)', 'Realizado (un)']].sum()
        st.bar_chart(df_turno)

    with col_graf2:
        st.markdown("**Tempo de Parada por Produto (min)**")
        # Agrupa os dados por produto
        df_produto = df.groupby('Produto')['Parada (min)'].sum()
        st.bar_chart(df_produto)

    st.divider()

    # --- Tabela Original ---
    st.subheader("📋 Base de Dados Completa")
    st.dataframe(df, use_container_width=True)

except Exception as e:
    st.error(f"Ocorreu um erro no processamento: {e}")