output "cluster_name" {
  value = module.eks.cluster_name
}

output "cluster_endpoint" {
  value = module.eks.cluster_endpoint
}

output "catalog_ecr_url" {
  value = aws_ecr_repository.catalog.repository_url
}

output "orders_ecr_url" {
  value = aws_ecr_repository.orders.repository_url
}

output "region" {
  value = var.aws_region
}
