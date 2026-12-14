# Architecture notes

## Network
Terraform creates a VPC across two availability zones, public subnets for internet-facing infrastructure, and private subnets for EKS worker nodes. A single NAT gateway is used to reduce cost compared with one per AZ; it is a single-AZ egress dependency and not a highly available production design.

## Compute and registry
EKS runs managed worker nodes in private subnets. ECR stores separate immutable image repositories for catalog and orders with scan-on-push and lifecycle cleanup.

## Application
Catalog and orders are separate HTTP services. Orders calls catalog through Kubernetes DNS using the internal ClusterIP service. Kubernetes manifests include health checks, non-root security contexts, resource requests/limits and horizontal pod autoscaling.

## Delivery
GitHub Actions validates Terraform and builds/scans container images. OIDC publishing and infrastructure apply require explicit IAM role setup and protected environment approval; they are described but not enabled by default. Argo CD watches the Kubernetes directory in Git.

## Limitations
The sample does not include an ingress controller/load balancer, database, application authentication, TLS termination, application metrics instrumentation, or multi-AZ NAT. Add these deliberately for a production design rather than assuming they are present.