import pulumi
import pulumi_kubernetes as k8s

from infra.k8s_provider import provider

monitoring = k8s.helm.v3.Release(
    "kube-prometheus-stack",

    chart="kube-prometheus-stack",

    repository_opts={
        "repo": "https://prometheus-community.github.io/helm-charts"
    },

    namespace="monitoring",

    create_namespace=True,

    values={

    "grafana": {

        "fullnameOverride": "grafana",

        "adminPassword": "admin123!",

        "service": {
            "type": "LoadBalancer"
        }
    },

    "prometheus": {
        "fullnameOverride": "prometheus"
    },

    "alertmanager": {
        "fullnameOverride": "alertmanager"
    }
},

    opts=pulumi.ResourceOptions(
        provider=provider
    )
)