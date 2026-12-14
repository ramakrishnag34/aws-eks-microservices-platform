# Prerequisites

- AWS account with permissions for VPC, EKS, IAM, EC2 and ECR.
- AWS CLI v2, Terraform >= 1.6, kubectl, Docker, Git and optionally Helm.
- Configure a billing budget and alert before provisioning.

Use a dedicated least-privilege IAM role. Never commit access keys, kubeconfig, Terraform state, or real application secrets.

## Cost warning
EKS control-plane hours, EC2 workers, NAT gateways, EBS, ECR storage, CloudWatch logs and data transfer may incur charges. Review current regional pricing before applying.