import pulumi_kubernetes as k8s
import pulumi

from infra.k8s_provider import provider

labels = {
    "app": "redis",
    "role": "replica",
    "tier": "backend"
}

redis_replica_deployment = k8s.apps.v1.Deployment(
    "redis-replica",

    spec={
        "selector": {
            "matchLabels": labels
        },

        "replicas": 2,

        "template": {
            "metadata": {
                "labels": labels
            },

            "spec": {
                "containers": [{
                    "name": "redis",
                    "image": "pulumi/guestbook-redis-replica",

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

redis_replica_service = k8s.core.v1.Service(
    "redis-replica-service",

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