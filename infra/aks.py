from pulumi_azure_native import resources
from pulumi_azure_native import containerservice

# Resource Group
resource_group = resources.ResourceGroup(
    "guestbook-rg",
    location="Central US"
)

# AKS Cluster
cluster = containerservice.ManagedCluster(
    "guestbook-aks",

    resource_group_name=resource_group.name,
    location=resource_group.location,

    dns_prefix="guestbookaks",

    identity={
        "type": "SystemAssigned"
    },

    kubernetes_version="1.34.7",

    agent_pool_profiles=[{
        "name": "systempool",
        "count": 2,
        "vm_size": "Standard_D2s_v3",
        "mode": "System",
        "type": "VirtualMachineScaleSets",
        "os_type": "Linux",
    }],

    network_profile={
        "network_plugin": "azure",
        "load_balancer_sku": "standard",
    }
)