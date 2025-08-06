# 🚀 Ethereum Node Monitoring con Prometheus y Grafana

Este proyecto implementa un sistema completo de monitorización para un nodo Ethereum en la red de prueba **Sepolia**, utilizando herramientas modernas de observabilidad como **Prometheus**, **Grafana**, y contenedores **Docker**.

---

## 🔧 Infraestructura desplegada

- ⛏️ **Nodo Ethereum Geth** (execution client) corriendo en testnet Sepolia
- ⚖️ **Cliente Beacon y Validator** con Prysm (consensus layer)
- 🔹 **Exporter externo**: `samcm/ethereum-metrics-exporter` para exponer métricas del nodo
- 📊 **Prometheus** como sistema de recopilación de métricas
- 🌍 **Grafana** como plataforma de visualización

---

## 📊 Métricas monitoreadas

Gracias al exporter se recolectan métricas con los siguientes prefijos:

- `eth_exe_` → Métricas de la *Execution Layer*
- `eth_con_` → Métricas de la *Consensus Layer*

Entre las métricas disponibles:

- Bloque actual
- Gas usado
- Peers conectados
- Estado de sincronización
- Transacciones por bloque
- Datos del cliente beacon (slots, delay, sync state)

---

## 📁 Configuración modular

Se organizó el proyecto en archivos separados para claridad y reutilización:

- `docker-compose.yml` → despliegue de nodo Ethereum
- `docker-compose.monitoring.yml` → despliegue del stack de monitoreo (Prometheus, Grafana, Exporter)

Además, la carpeta `monitor/` contiene:

```
monitor/
├── prometheus.yml
└── grafana/
    └── provisioning/
        ├── datasources/
        │   └── datasource.yaml
        └── dashboards/
            └── dashboard.yaml
```

---

## 🔽 Grafana

- ✔️ Instancia funcional corriendo en `http://localhost:3000`
- ✔️ Prometheus configurado como *Data Source*
- ⚡ Dashboard personalizado en proceso de integración basado en métricas `eth_exe_` y `eth_con_`
- 🔄 Experimentos exitosos importando dashboards desde Grafana.com para adaptarlos al nodo Ethereum

---

## ✅ Logros técnicos

- Conexión estable entre Prometheus y el Exporter personalizado
- Prometheus scrapeando correctamente desde `http://geth-exporter:9101/metrics`
- Validación de métricas con `curl` + `grep`
- Relabeling y `prometheus.yml` configurado para monitorear contenedores
- Pruebas automáticas exitosas con `pytest`

---

## 📷 Evidencias visuales

![Contenedores activos](screen/Docker.png)
![Targets UP en Prometheus](screen/Prometheus.png)

---

## 📍 Estado actual

El stack de monitoreo se encuentra 100% funcional y operativo. El dashboard personalizado está en proceso de integración final.

---

## 🌐 English Summary

**Ethereum Node Monitoring with Prometheus and Grafana**

This project sets up a full monitoring stack for an Ethereum node running on the Sepolia testnet. Using Docker containers, it integrates:

- Geth (execution client)
- Prysm (consensus client and validator)
- samcm/ethereum-metrics-exporter
- Prometheus for metric collection
- Grafana for visualization

Execution and consensus layer metrics (eth\_exe\_ and eth\_con\_) are collected and displayed. Configuration is modular, and dashboards are being integrated.

---

