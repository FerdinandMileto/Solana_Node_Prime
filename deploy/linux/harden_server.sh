#!/bin/bash
# SOLANA NODE INFRASTRUCTURE SECURITY & MONITORING
# Creado por: La Entidad Híbrida (Ingeniero + Antigravity)

echo "[*] Iniciando Securización de Infraestructura Solana..."

# 1. Optimización del Kernel para Nodos RPC (UDP High Traffic)
sudo sysctl -w net.core.rmem_max=134217728
sudo sysctl -w net.core.wmem_max=134217728

# 2. Creación del Servicio Systemd (Alta Disponibilidad)
cat <<EOF | sudo tee /etc/systemd/system/solana-etl.service
[Unit]
Description=Solana ETL Alpha Prime Collector
After=network.target solana-validator.service

[Service]
Type=simple
User=solana
WorkingDirectory=/home/solana/sis
ExecStart=/usr/bin/python3 /home/solana/sis/solana_prime_etl.py
Restart=always
RestartSec=10
StandardOutput=append:/var/log/solana_collector/app.log
StandardError=append:/var/log/solana_collector/error.log

[Install]
WantedBy=multi-user.target
EOF

# 3. Reglas de Firewall (UFW) para RPC y P2P
sudo ufw allow 8899/tcp   # RPC Port
sudo ufw allow 8900/tcp   # RPC PubSub
sudo ufw allow 8000/tcp   # Prometheus Metrics
sudo ufw allow 8001:8020/udp # Shred/Gossip Ports

echo "[+] Infraestructura lista para el Despegue Alpha Prime."
