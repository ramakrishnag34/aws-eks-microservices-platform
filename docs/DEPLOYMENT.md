# Deployment guide

## Terraform
```bash
cd terraform
cp terraform.tfvars.example terraform.tfvars
# Edit values for your account and region.
terraform fmt -recursive
terraform init
terraform validate
terraform plan
```

For shared use, create an encrypted, versioned S3 state bucket first and configure it using `backend.hcl.example`:
```bash
terraform init -backend-config=backend.hcl
```
Inspect the plan and expected charges before `terraform apply`.

## Configure cluster access
```bash
aws eks update-kubeconfig --region ap-south-1 --name eks-microservices
kubectl get nodes
```

## Build and publish
Build each service image from `app/catalog` and `app/orders`. Authenticate Docker to the ECR repositories created by Terraform, tag images with an immutable commit SHA, and push. Replace the image placeholders in the Kubernetes manifests with your account ID, region, and image tag.

## Deploy workloads
```bash
kubectl apply -f ../k8s/namespace.yaml
kubectl apply -f ../k8s/catalog.yaml
kubectl apply -f ../k8s/orders.yaml
kubectl apply -f ../k8s/autoscaling.yaml
kubectl apply -f ../k8s/network-policy.yaml
kubectl -n microservices get pods,svc,hpa
```
The NetworkPolicy requires a CNI that enforces Kubernetes NetworkPolicy. Verify enforcement before relying on it.

## Test service communication
```bash
kubectl -n microservices port-forward svc/orders 8080:8080
curl http://localhost:8080/
```

## Argo CD
Install Argo CD using its official installation guide, then apply `argocd/application.yaml`. The sample tracks `main` and the `k8s` directory. Use environment overlays and protected approvals for real promotion workflows.

## Cleanup
Run `terraform destroy` from the same workspace/backend. Verify EKS, EC2, NAT gateway, EBS, load balancers and ENIs are removed. Retain or delete state storage according to your retention policy.