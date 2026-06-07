import pulumi
import pulumi_kubernetes as k8s

from infra.k8s_provider import provider

labels = {
    "app": "guestbook",
    "tier": "frontend"
}

frontend_deployment = k8s.apps.v1.Deployment(
    "frontend",

    spec={

        "replicas": 3,

        "selector": {
            "matchLabels": labels
        },

        "template": {

            "metadata": {
                "labels": labels,

              "annotations": {
                "prometheus.io/scrape": "true",
                "prometheus.io/port": "9113",
                "prometheus.io/path": "/metrics"
}
            },

            "spec": {

                "containers": [

    {
        "name": "php-redis",

        "image": "pulumi/guestbook-php-redis",

        "ports": [{
            "containerPort": 80
        }]
    },

    {
        "name": "nginx-exporter",

        "image": "nginx/nginx-prometheus-exporter:1.1.0",

        "args": [
            "-nginx.scrape-uri=http://127.0.0.1:80"
        ],

        "ports": [{
            "containerPort": 9113
        }]
    }
]
            }
        }
    },

    opts=pulumi.ResourceOptions(
        provider=provider
    )
)

frontend_service = k8s.core.v1.Service(
    "frontend-service",

    metadata={
        "labels": labels
    },

    spec={

        "type": "LoadBalancer",

       "ports": [
    {
        "name": "http",
        "port": 80,
        "targetPort": 80
    },

    {
        "name": "metrics",
        "port": 9113,
        "targetPort": 9113
    }
],

        "selector": labels
    },

    opts=pulumi.ResourceOptions(
        provider=provider
    )
)