"""
Solana Alpha Prime - Public Demo Dashboard
Streamlit app para demostración sin datos sensibles
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta

# Configuración de página
st.set_page_config(
    page_title="Solana Alpha Prime - Live Demo",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personalizado
st.markdown("""
<style>
    .big-metric {
        font-size: 48px;
        font-weight: bold;
        color: #00ff41;
    }
    .status-good {
        color: #00ff41;
    }
    .status-warning {
        color: #ffaa00;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.image("https://cryptologos.cc/logos/solana-sol-logo.png", width=100)
    st.title("Solana Alpha Prime")
    st.markdown("---")
    
    st.subheader("⚙️ System Status")
    st.metric("RPC Node", "🟢 ONLINE")
    st.metric("ETL Pipeline", "🟢 ACTIVE")
    st.metric("Database", "🟢 HEALTHY")
    
    st.markdown("---")
    st.caption("Demo Dashboard - Mock Data")

# Generar datos mock
def generate_mock_data(hours=24):
    """Genera datos simulados para demostración"""
    timestamps = pd.date_range(
        end=datetime.now(),
        periods=hours*60,
        freq='1min'
    )
    
    return pd.DataFrame({
        'timestamp': timestamps,
        'latency_ms': np.random.gamma(2, 20, len(timestamps)),  # Distribución realista
        'throughput_tx_s': np.random.normal(2300, 200, len(timestamps)),
        'token_price': np.cumsum(np.random.randn(len(timestamps))) * 0.01 + 1.5,
        'liquidity': np.random.uniform(80000, 120000, len(timestamps)),
        'cpu_percent': np.random.beta(3, 5, len(timestamps)) * 100,
        'memory_gb': np.random.uniform(8, 12, len(timestamps))
    })

# Título principal
st.title("⚡ Solana Alpha Prime - Real-Time Monitoring")
st.caption("Enterprise RPC Infrastructure & ETL Pipeline")

# Métricas principales
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "RPC Latency (P95)",
        "87ms",
        "-8ms",
        delta_color="inverse"
    )

with col2:
    st.metric(
        "ETL Throughput",
        "2.3k tx/s",
        "+150 tx/s"
    )

with col3:
    st.metric(
        "Tokens Tracked",
        "1,247",
        "+23"
    )

with col4:
    st.metric(
        "Uptime",
        "99.84%",
        "+0.1%"
    )

st.markdown("---")

# Generar datos
data = generate_mock_data(hours=24)

# Tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "📈 Performance",
    "🔍 Latency Analysis",
    "💹 Token Tracking",
    "💻 System Resources"
])

with tab1:
    st.subheader("ETL Pipeline Throughput")
    
    fig_throughput = go.Figure()
    fig_throughput.add_trace(go.Scatter(
        x=data['timestamp'],
        y=data['throughput_tx_s'],
        mode='lines',
        name='Throughput',
        line=dict(color='#00ff41', width=2),
        fill='tozeroy',
        fillcolor='rgba(0, 255, 65, 0.1)'
    ))
    
    fig_throughput.update_layout(
        title="Transactions per Second (Real-Time)",
        xaxis_title="Time",
        yaxis_title="tx/s",
        hovermode='x unified',
        template='plotly_dark',
        height=400
    )
    
    st.plotly_chart(fig_throughput, use_container_width=True)
    
    # Estadísticas
    col1, col2, col3 = st.columns(3)
    col1.metric("Mean", f"{data['throughput_tx_s'].mean():.0f} tx/s")
    col2.metric("Peak", f"{data['throughput_tx_s'].max():.0f} tx/s")
    col3.metric("Min", f"{data['throughput_tx_s'].min():.0f} tx/s")

with tab2:
    st.subheader("RPC Latency Distribution")
    
    # Histograma
    fig_latency_hist = px.histogram(
        data,
        x='latency_ms',
        nbins=50,
        title="Latency Distribution",
        labels={'latency_ms': 'Latency (ms)', 'count': 'Frequency'},
        color_discrete_sequence=['#00ff41']
    )
    fig_latency_hist.update_layout(template='plotly_dark')
    
    st.plotly_chart(fig_latency_hist, use_container_width=True)
    
    # Percentiles
    st.subheader("Percentile Analysis")
    
    percentiles = {
        'P50': np.percentile(data['latency_ms'], 50),
        'P90': np.percentile(data['latency_ms'], 90),
        'P95': np.percentile(data['latency_ms'], 95),
        'P99': np.percentile(data['latency_ms'], 99)
    }
    
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("P50 (Median)", f"{percentiles['P50']:.1f}ms")
    col2.metric("P90", f"{percentiles['P90']:.1f}ms")
    col3.metric("P95", f"{percentiles['P95']:.1f}ms", 
                "✅ SLA Met" if percentiles['P95'] < 100 else "⚠️ SLA Warning")
    col4.metric("P99", f"{percentiles['P99']:.1f}ms")

with tab3:
    st.subheader("Token Price Tracking")
    
    fig_price = go.Figure()
    fig_price.add_trace(go.Candlestick(
        x=data['timestamp'][::60],  # Hourly
        open=data['token_price'][::60],
        high=data['token_price'][::60] * 1.02,
        low=data['token_price'][::60] * 0.98,
        close=data['token_price'][::60],
        name='SOL/USDC'
    ))
    
    fig_price.update_layout(
        title="SOL/USDC Price Movement (24h)",
        xaxis_title="Time",
        yaxis_title="Price (USDC)",
        template='plotly_dark',
        height=400
    )
    
    st.plotly_chart(fig_price, use_container_width=True)
    
    # Liquidity
    fig_liquidity = go.Figure()
    fig_liquidity.add_trace(go.Scatter(
        x=data['timestamp'],
        y=data['liquidity'],
        mode='lines',
        name='Liquidity',
        line=dict(color='#4da6ff', width=2)
    ))
    
    fig_liquidity.update_layout(
        title="Liquidity Pool (USDC)",
        xaxis_title="Time",
        yaxis_title="Liquidity ($)",
        template='plotly_dark',
        height=300
    )
    
    st.plotly_chart(fig_liquidity, use_container_width=True)

with tab4:
    st.subheader("System Resource Usage")
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig_cpu = go.Figure()
        fig_cpu.add_trace(go.Scatter(
            x=data['timestamp'],
            y=data['cpu_percent'],
            mode='lines',
            name='CPU',
            line=dict(color='#ff6b6b', width=2),
            fill='tozeroy'
        ))
        
        fig_cpu.update_layout(
            title="CPU Usage",
            xaxis_title="Time",
            yaxis_title="Percent",
            template='plotly_dark',
            height=300
        )
        
        st.plotly_chart(fig_cpu, use_container_width=True)
    
    with col2:
        fig_mem = go.Figure()
        fig_mem.add_trace(go.Scatter(
            x=data['timestamp'],
            y=data['memory_gb'],
            mode='lines',
            name='Memory',
            line=dict(color='#ffaa00', width=2),
            fill='tozeroy'
        ))
        
        fig_mem.update_layout(
            title="Memory Usage",
            xaxis_title="Time",
            yaxis_title="GB",
            template='plotly_dark',
            height=300
        )
        
        st.plotly_chart(fig_mem, use_container_width=True)
    
    # Métricas actuales
    st.subheader("Current System Status")
    col1, col2, col3 = st.columns(3)
    col1.metric("CPU Average", f"{data['cpu_percent'].mean():.1f}%")
    col2.metric("Memory Average", f"{data['memory_gb'].mean():.1f}GB")
    col3.metric("Storage Used", "487 GB / 1 TB")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center'>
    <p>🛡️ <strong>Solana Alpha Prime</strong> - Enterprise RPC Infrastructure</p>
    <p>Built by Hybrid Entity | <a href='https://github.com/ferdinandmiletori/  >GitHub</a></p>
</div
""", unsafe_allow_html=True)