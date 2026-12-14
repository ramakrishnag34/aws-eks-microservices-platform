# CI/CD and GitHub Actions OIDC

The included workflows validate Terraform and build/scan both service images. They do not push to ECR or automatically apply Terraform.

To enable ECR publishing:
1. Configure the GitHub OIDC provider `token.actions.githubusercontent.com` in IAM.
2. Create a trust policy restricting `aud` to `sts.amazonaws.com` and `sub` to this repository and intended branch/environment.
3. Grant only the ECR push permissions required for the two project repositories.
4. Store the role ARN and region as GitHub Actions variables.
5. Add a publish job with `id-token: write`, `aws-actions/configure-aws-credentials`, ECR login and immutable SHA tags.

Do not add long-lived AWS access keys as GitHub secrets. Use a separate role and protected GitHub Environment approval for Terraform apply. Keep validation and deployment roles separate.

For hardened supply-chain security, pin third-party actions to reviewed full commit SHAs and automate updates.