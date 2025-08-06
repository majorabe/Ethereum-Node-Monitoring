🚀 Ethereum Node Monitoring con Prometheus y Grafana
Este proyecto logró integrar un sistema de monitoreo completo para un nodo Ethereum en la red de prueba Sepolia, utilizando contenedores Docker y herramientas modernas de observabilidad. A continuación, se detallan los hitos alcanzados:

🔧 Infraestructura desplegada
Nodo Ethereum Geth (execution client) corriendo en testnet Sepolia

Cliente Beacon y Validator con Prysm (consensus layer)

Exporter externo: samcm/ethereum-metrics-exporter para exponer métricas específicas del nodo

Prometheus como sistema de recopilación de métricas

Grafana como plataforma de visualización de métricas

📊 Métricas monitoreadas
Gracias al ethereum-metrics-exporter, se obtuvieron métricas bajo los prefijos:

eth_exe_ (Execution Layer)

eth_con_ (Consensus Layer)

Estas métricas incluyen:

Bloques actuales, uso de gas, peers conectados, estado de sincronización, dificultad, transacciones, etc.

Datos de sincronización del cliente beacon

📁 Configuración modular
Se organizaron los servicios en archivos docker-compose separados:

docker-compose.yml: despliegue del nodo Ethereum

docker-compose.monitoring.yml: despliegue del stack de monitoreo

📈 Grafana
Instancia funcional de Grafana conectada a Prometheus como datasource

Dashboard en proceso de integración personalizado para nodos Ethereum, basado en las métricas eth_exe_ y eth_con_

Experimentos exitosos con dashboards de ArgoCD como referencia de integración

✅ Logros técnicos
Conexión estable entre Prometheus y el Exporter

Prometheus scrapeando métricas correctamente desde http://geth-exporter:9101/metrics

Validación exitosa con curl de métricas relevantes

Configuración de prometheus.yml y relabeling adecuado

Importación y prueba de dashboards en Grafana