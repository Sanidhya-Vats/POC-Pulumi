import pulumi_kubernetes as k8s
import pulumi

from infra.k8s_provider import provider

labels = {
    "app": "redis",
    "role": "leader",
    "tier": "backend"
}

redis_leader_deployment = k8s.apps.v1.Deployment(
    "redis-leader",

    spec={
        "selector": {
            "matchLabels": labels
        },

        "replicas": 1,

        "template": {
            "metadata": {
                "labels": labels
            },

            "spec": {
                "containers": [{
                    "name": "redis",
                    "image": "redis:6.0",

                    "ports": [{
                        "containerPort": 6379
                    }]
                }]
            }
        }
    },

    opts=pulumi.ResourceOptions(
        provider=provider
    )
)

redis_leader_service = k8s.core.v1.Service(
    "redis-leader-service",

    metadata={
        "labels": labels
    },

    spec={
        "ports": [{
            "port": 6379,
            "targetPort": 6379
        }],

        "selector": labels
    },

    opts=pulumi.ResourceOptions(
        provider=provider
    )
)