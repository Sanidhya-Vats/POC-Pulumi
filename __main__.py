import pulumi
import pulumi_kubernetes as k8s

from infra.aks import cluster
from infra.k8s_provider import provider

from app.redis_leader import *
from app.redis_replica import *
from app.frontend import *
from app.monitoring import *

# Get Grafana Service
grafana_service = k8s.core.v1.Service.get(
    "grafana",

    "monitoring/grafana",

    opts=pulumi.ResourceOptions(
        provider=provider,
        depends_on=[monitoring]
    )
)

# Extract LoadBalancer IP
grafana_ip = grafana_service.status.apply(
    lambda status:
        status.load_balancer.ingress[0].ip
        if status.load_balancer
        and status.load_balancer.ingress
        else "pending"
)

# Outputs
pulumi.export("cluster_name", cluster.name)

pulumi.export(
    "grafana_url",
    grafana_ip.apply(
        lambda ip: f"http://{ip}"
    )
)

pulumi.export("grafana_username", "admin")
pulumi.export("grafana_password", "admin123!")