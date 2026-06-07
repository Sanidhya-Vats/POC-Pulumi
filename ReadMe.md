# AKS Guestbook Monitoring with Pulumi Python

## Overview

This project deploys a Kubernetes Guestbook application on Azure Kubernetes Service (AKS) using Pulumi Python.

The deployment includes:

* Azure Kubernetes Service (AKS)
* Guestbook Frontend Application
* Redis Leader and Replica
* Prometheus Monitoring Stack
* Grafana Dashboard
* Kubernetes Resource Monitoring
* Prometheus Metrics Scraping
* Grafana LoadBalancer Exposure

---

# Architecture

The infrastructure and Kubernetes resources are provisioned using Pulumi Python.

Components deployed:

* AKS Cluster
* Kubernetes Guestbook Application
* Redis Backend Services
* Prometheus
* Grafana
* kube-prometheus-stack Helm Chart
* Node Exporter
* kube-state-metrics

---

# Project Structure

```text
aks-guestbook-monitoring/
│
├── Pulumi.yaml
├── Pulumi.dev.yaml
├── requirements.txt
├── README.md
├── .gitignore
├── __main__.py
│
├── infra/
│   ├── aks.py
│   └── k8s_provider.py
│
├── app/
│   ├── frontend.py
│   ├── redis_leader.py
│   ├── redis_replica.py
│   └── monitoring.py

```

---

# Prerequisites

Install the following tools:

* Python 3.10+
* Pulumi CLI
* Azure CLI
* kubectl

---

# Install Dependencies

Create Python virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install Python packages:

```bash
pip install -r requirements.txt
```

---

# Azure Authentication

Login to Azure:

```bash
az login
```

Set Azure subscription:

```bash
az account set --subscription <SUBSCRIPTION_ID>
```

---

# Initialize Pulumi Stack

```bash
pulumi stack init dev
```

---

# Deploy Infrastructure

Preview deployment:

```bash
pulumi preview
```

Deploy infrastructure:

```bash
pulumi up
```

Approve deployment when prompted.

Deployment takes approximately 10–15 minutes.

---

# Verify AKS Cluster

Check Kubernetes nodes:

```bash
kubectl get nodes
```

---

# Verify Guestbook Application

Check Kubernetes services:

```bash
kubectl get svc
```

Locate the external IP for:

```text
frontend-service
```

Open the external IP in a browser to access the Guestbook application.

---

# Verify Monitoring Stack

Check monitoring services:

```bash
kubectl get svc -n monitoring
```

Services deployed include:

* grafana
* prometheus
* alertmanager
* kube-state-metrics
* node-exporter

---

# Grafana Access

Grafana URL is exported through Pulumi outputs.

Get Grafana URL:

```bash
pulumi stack output grafana_url
```

Example:

```text
http://<GRAFANA-EXTERNAL-IP>
```

---

# Grafana Credentials

Username:

```text
admin
```

Password:

```text
admin123!
```

---

# Access Prometheus

Port-forward Prometheus locally:

```bash
kubectl port-forward svc/prometheus \
9090:9090 -n monitoring
```

Open:

```text
http://localhost:9090
```

---

# Verify Metrics Scraping

In Prometheus:

Navigate to:

```text
Status → Targets
```

Verify that Guestbook frontend metrics target is UP.

---

# Example Prometheus Queries

## Request Metrics

```promql
nginx_http_requests_total
```

## CPU Usage

```promql
sum(rate(container_cpu_usage_seconds_total[5m])) by (pod)
```

## Memory Usage

```promql
container_memory_usage_bytes
```

---

# Grafana Dashboards

Grafana automatically includes Kubernetes dashboards provided by kube-prometheus-stack.

Available dashboards include:

* Kubernetes Cluster Metrics
* Node Metrics
* Pod Metrics
* Resource Usage Metrics

---

# Cleanup

Destroy infrastructure:

```bash
pulumi destroy
```

Remove Pulumi stack:

```bash
pulumi stack rm dev
```
