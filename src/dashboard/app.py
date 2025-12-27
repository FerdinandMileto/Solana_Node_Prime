import streamlit as st
import pandas as pd
import plotly.express as px
from src.core.database import DatabaseManager

class AlphaDash:
    def __init__(self):
        self.db = DatabaseManager()

    def run(self):
        st.set_page_config(page_title="Alpha Prime HQ", layout="wide")
        st.title("🛡️ Solana Alpha Prime Dashboard")
        st.sidebar.title("Configuración")
        
        if st.sidebar.button("Refrescar Sensores"):
            st.rerun()

        self.display_metrics()

    def display_metrics(self):
        conn = self.db.get_connection()
        if not conn:
            st.error("Error conectando a la base de datos de infraestructura.")
            return

        query = "SELECT * FROM token_metrics_history ORDER BY timestamp DESC LIMIT 100"
        df = pd.read_sql(query, conn)
        
        if not df.empty:
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Último Precio", f"${df.iloc[0]['price_usd']:.8f}")
                st.line_chart(df.set_index('timestamp')['price_usd'])
            with col2:
                st.metric("Liquidez Snapshot", f"${df.iloc[0]['liquidity_usd']:,.2f}")
                st.area_chart(df.set_index('timestamp')['liquidity_usd'])
            
            st.table(df.head(10))
        else:
            st.warning("Esperando señales del Ledger...")

if __name__ == "__main__":
    app = AlphaDash()
    app.run()
