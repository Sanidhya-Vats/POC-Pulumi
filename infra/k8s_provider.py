import base64
import pulumi
import base64

import pulumi_kubernetes as k8s

from pulumi_azure_native import containerservice
from infra.aks import cluster
from infra.aks import resource_group

# Get kubeconfig
creds = containerservice.list_managed_cluster_user_credentials_output(
    resource_group_name=resource_group.name,
    resource_name=cluster.name,
)

# Decode kubeconfig
kubeconfig = creds.kubeconfigs[0].value.apply(
    lambda enc: base64.b64decode(enc).decode()
)

# Kubernetes Provider
provider = k8s.Provider(
    "aks-provider",
    kubeconfig=kubeconfig
)