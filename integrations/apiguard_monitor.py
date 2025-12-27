"""
Solana Alpha Prime <-> APIGuard Integration
Monitorea salud del RPC Solana usando APIGuard
"""

import requests
import time
import json
from datetime import datetime
from typing import Dict, Optional

class SolanaRPCMonitor:
    """Integración con APIGuard para monitoreo continuo"""
    
    def __init__(self, 
                 apiguard_url: str = "http://localhost:8080",
                 solana_rpc: str = "http://localhost:8899"):
        self.apiguard_url = apiguard_url
        self.solana_rpc = solana_rpc
        self.registered = False
    
    def check_apiguard_health(self) -> bool:
        """Verifica que APIGuard esté corriendo"""
        try:
            response = requests.get(
                f"{self.apiguard_url}/actuator/health",
                timeout=5
            )
            return response.status_code == 200
        except requests.RequestException:
            return False
    
    def register_for_monitoring(self) -> bool:
        """Registra el RPC Solana en APIGuard"""
        if not self.check_apiguard_health():
            print("❌ APIGuard no está disponible en", self.apiguard_url)
            print("   Asegúrate de ejecutar: cd apiguard && mvn spring-boot:run")
            return False
        
        payload = {
            "url": f"{self.solana_rpc}/health",
            "method": "GET",
            "timeoutSeconds": 5,
            "followRedirects": True
        }
        
        try:
            response = requests.post(
                f"{self.apiguard_url}/api/health/monitor/register",
                json=payload,
                timeout=10
            )
            
            if response.status_code in [200, 201]:
                self.registered = True
                print(f"✅ Solana RPC registrado en APIGuard")
                print(f"   Endpoint: {self.solana_rpc}/health")
                print(f"   Monitor URL: {self.apiguard_url}/swagger-ui.html")
                return True
            else:
                print(f"❌ Error al registrar: {response.status_code}")
                return False
                
        except requests.RequestException as e:
            print(f"❌ Error de conexión: {e}")
            return False
    
    def get_latency_stats(self) -> Optional[Dict]:
        """Obtiene estadísticas de latencia del RPC"""
        try:
            response = requests.get(
                f"{self.apiguard_url}/api/analytics/latency-stats",
                params={"endpoint": f"{self.solana_rpc}/health"},
                timeout=10
            )
            
            if response.status_code == 200:
                return response.json()
            return None
            
        except requests.RequestException:
            return None
    
    def detect_anomalies(self, threshold: float = 2.0) -> Optional[Dict]:
        """Detecta anomalías en latencia usando Z-score"""
        try:
            response = requests.get(
                f"{self.apiguard_url}/api/analytics/anomalies",
                params={
                    "endpoint": f"{self.solana_rpc}/health",
                    "threshold": threshold
                },
                timeout=10
            )
            
            if response.status_code == 200:
                return response.json()
            return None
            
        except requests.RequestException:
            return None
    
    def get_sla_report(self) -> Optional[Dict]:
        """Obtiene reporte de cumplimiento SLA"""
        try:
            response = requests.get(
                f"{self.apiguard_url}/api/analytics/sla-report",
                params={"endpoint": f"{self.solana_rpc}/health"},
                timeout=10
            )
            
            if response.status_code == 200:
                return response.json()
            return None
            
        except requests.RequestException:
            return None
    
    def print_stats(self, stats: Dict):
        """Imprime estadísticas formateadas"""
        print("\n" + "="*60)
        print(f"📊 SOLANA RPC STATISTICS - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("="*60)
        
        if not stats:
            print("❌ No statistics available yet. Wait for more data...")
            return
        
        print(f"\n⏱️  LATENCY METRICS:")
        print(f"   Mean: {stats.get('mean', 'N/A')}ms")
        print(f"   Median: {stats.get('median', 'N/A')}ms")
        print(f"   Std Dev: {stats.get('standardDeviation', 'N/A')}ms")
        
        print(f"\n📈 PERCENTILES (SLA Metrics):")
        print(f"   P50: {stats.get('p50', 'N/A')}ms")
        print(f"   P90: {stats.get('p90', 'N/A')}ms")
        print(f"   P95: {stats.get('p95', 'N/A')}ms", end="")
        
        p95 = stats.get('p95')
        if p95 and p95 < 100:
            print(" ✅ (SLA Met: < 100ms)")
        elif p95:
            print(" ⚠️  (SLA Warning: > 100ms)")
        else:
            print()
        
        print(f"   P99: {stats.get('p99', 'N/A')}ms")
        
        print(f"\n🎯 PERFORMANCE GRADE: {stats.get('performanceGrade', 'N/A')}")
        
        grade = stats.get('performanceGrade')
        if grade == 'A':
            print("   Status: 🟢 Excellent (< 200ms P95)")
        elif grade == 'B':
            print("   Status: 🟡 Good (200-500ms P95)")
        elif grade == 'C':
            print("   Status: 🟠 Acceptable (500-1000ms P95)")
        else:
            print("   Status: 🔴 Needs Attention")
        
        print(f"\n📊 DATA POINTS: {stats.get('totalSamples', 0)} samples")
        print("="*60 + "\n")
    
    def check_anomalies_and_alert(self, anomaly_report: Dict):
        """Revisa anomalías y genera alertas"""
        if not anomaly_report:
            return
        
        anomalies = anomaly_report.get('anomalies', [])
        severity = anomaly_report.get('severity', 'LOW')
        
        if not anomalies:
            return
        
        print("\n" + "!"*60)
        print(f"⚠️  ANOMALIES DETECTED - Severity: {severity}")
        print("!"*60)
        
        for i, anomaly in enumerate(anomalies[:5], 1):  # Top 5
            print(f"\n{i}. {anomaly.get('description')}")
            print(f"   Time: {anomaly.get('timestamp')}")
            print(f"   Value: {anomaly.get('value')}ms (expected: {anomaly.get('expectedValue')}ms)")
            print(f"   Z-Score: {anomaly.get('zScore')} σ")
        
        if len(anomalies) > 5:
            print(f"\n   ... and {len(anomalies) - 5} more anomalies")
        
        print(f"\n💡 Recommendation: {anomaly_report.get('recommendation')}")
        print("!"*60 + "\n")
    
    def monitoring_loop(self, interval_seconds: int = 60):
        """Loop principal de monitoreo"""
        print(f"\n🔄 Starting monitoring loop (interval: {interval_seconds}s)")
        print("   Press Ctrl+C to stop\n")
        
        iteration = 0
        
        try:
            while True:
                iteration += 1
                print(f"[Iteration {iteration}] Fetching metrics...")
                
                # Obtener estadísticas
                stats = self.get_latency_stats()
                if stats:
                    self.print_stats(stats)
                
                # Detectar anomalías cada 5 iteraciones
                if iteration % 5 == 0:
                    print("🔍 Running anomaly detection...")
                    anomalies = self.detect_anomalies(threshold=2.0)
                    if anomalies:
                        self.check_anomalies_and_alert(anomalies)
                
                # SLA report cada 10 iteraciones
                if iteration % 10 == 0:
                    print("📋 Generating SLA report...")
                    sla = self.get_sla_report()
                    if sla:
                        print(f"\n   SLA Compliance: {'✅ PASS' if sla.get('meetsLatencySLA') else '❌ FAIL'}")
                        print(f"   P95 Latency: {sla.get('p95Latency')}ms (target: < 1000ms)")
                        print(f"   Performance Grade: {sla.get('performanceGrade')}\n")
                
                time.sleep(interval_seconds)
                
        except KeyboardInterrupt:
            print("\n\n🛑 Monitoring stopped by user")
            print("   Final statistics saved to apiguard dashboard")


def main():
    """Función principal"""
    print("""
    ╔══════════════════════════════════════════════════════════╗
    ║   Solana Alpha Prime + APIGuard Integration             ║
    ║   Real-time RPC Monitoring & Anomaly Detection          ║
    ╚══════════════════════════════════════════════════════════╝
    """)
    
    # Inicializar monitor
    monitor = SolanaRPCMonitor(
        apiguard_url="http://localhost:8080",
        solana_rpc="http://localhost:8899"
    )
    
    # Registrar endpoint
    print("\n1️⃣  Checking APIGuard availability...")
    if not monitor.register_for_monitoring():
        print("\n💡 To start APIGuard:")
        print("   cd ../apiguard")
        print("   mvn spring-boot:run")
        return
    
    print("\n2️⃣  Registration successful!")
    print(f"   View dashboard: http://localhost:8080/swagger-ui.html")
    print(f"   View metrics: http://localhost:8080/api/health/stats?url=http://localhost:8899/health")
    
    # Iniciar monitoreo
    print("\n3️⃣  Starting continuous monitoring...")
    monitor.monitoring_loop(interval_seconds=60)


if __name__ == "__main__":
    main()