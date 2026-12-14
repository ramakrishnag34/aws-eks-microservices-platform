# Cost and cleanup

This learning environment is not guaranteed to be free. EKS control-plane hours, EC2 workers, NAT gateway hourly/data processing, EBS, ECR storage, CloudWatch logs and load balancers can all be billable.

Before applying:
- Check current prices in the selected AWS region.
- Configure an AWS Budget and billing alerts.
- Use minimal worker capacity for short tests.
- Avoid leaving the cluster running when idle.

After testing:
1. Remove Argo CD and application resources installed separately.
2. Run `terraform destroy` from the same workspace/backend.
3. Verify EKS, EC2, NAT gateway, EBS, load balancers and ENIs are removed.
4. Review ECR images and CloudWatch log groups; delete only what is no longer needed.
5. Retain or securely delete Terraform state storage according to your policy.