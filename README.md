# AWS EKS Microservices Platform

A portfolio-grade AWS DevOps project demonstrating infrastructure as code, containerisation, Kubernetes deployment, CI/CD with GitHub Actions, GitOps with Argo CD, and observability.

> **Status:** Initial project scaffold. The repository contains implementation examples and deployment instructions. It has not been applied to an AWS account or validated against a live EKS cluster. Review costs, permissions, and configuration before deployment.

## Architecture

```text
Developer
   |
   v
GitHub repository
   |
   +--> GitHub Actions: test -> build -> scan -> push
   |                         |
   |                         v
   |                    Amazon ECR
   |
   +--> Terraform (manual / approved workflow)
                              |
                              v
                    VPC across 2 AZs
                              |
                         Amazon EKS
                              |
                    Kubernetes namespace
                       /          \
                 catalog-api    orders-api
                       \          /
                        ClusterIP
                              |
                       Argo CD GitOps
                              |
                   Prometheus + Grafana
```

## Repository layout

- `app/`: two small Python HTTP microservices and Dockerfiles.
- `terraform/`: VPC, EKS, managed node group, ECR, IAM/OIDC and cluster access configuration.
- `k8s/`: namespace, deployments, services, probes, resource limits, HPA and network policy.
- `helm/`: Helm chart for the sample services.
- `.github/workflows/`: CI image build/scan/push and Terraform validation workflows.
- `argocd/`: Argo CD application manifest.
- `monitoring/`: Prometheus/Grafana setup guidance.
- `docs/`: deployment, security, cost, and troubleshooting guides.

## Quick start

1. Read [Prerequisites](docs/PREREQUISITES.md) and [Deployment](docs/DEPLOYMENT.md).
2. Configure AWS credentials locally using a named AWS CLI profile or an approved identity provider. Do not commit credentials.
3. Copy `terraform/terraform.tfvars.example` to `terraform/terraform.tfvars` and set your values.
4. Run `terraform fmt -check -recursive`, `terraform init`, `terraform validate`, then inspect `terraform plan`.
5. Build and run the services locally with Docker before deploying to Kubernetes.
6. Configure GitHub Actions OIDC using the steps in [CI/CD](docs/CICD.md). No long-lived AWS access keys are required by the workflow.
7. Follow the GitOps and monitoring guides after the EKS cluster is available.

## Design choices

- GitHub Actions uses AWS OIDC rather than static AWS access keys.
- Terraform state is expected to be stored remotely in a dedicated, encrypted S3 bucket with versioning and restricted access. The backend is documented separately so the project does not assume an existing bucket.
- Workloads use non-root containers, health probes, resource requests/limits and Kubernetes service accounts.
- Secrets must be supplied through a managed secret solution; sample manifests do not contain real credentials.
- The sample is intentionally small. It is a learning/portfolio environment, not a production reference architecture.

## Cleanup

Destroy cloud resources when finished. Review [Cost and cleanup](docs/COST_AND_CLEANUP.md) before creating resources; EKS, NAT gateways, load balancers, and data transfer can incur charges.

## Interview walkthrough

Be prepared to explain:
- Why EKS and managed node groups were selected.
- How GitHub Actions obtains short-lived AWS credentials through OIDC.
- How Terraform state locking and drift detection work.
- How Kubernetes probes, requests/limits and HPA improve resilience.
- How Argo CD reconciles Git as the desired state.
- How you would troubleshoot pending pods, image-pull errors, failed nodes and service connectivity.

## Author

**Ramakrishna Giddalur** — AWS DevOps Engineer | Hyderabad, India

This project is an independently built portfolio demonstration. Update the author profile and add evidence (screenshots, test output, diagrams) only after you have personally run and verified those steps.
