# Troubleshooting

| Symptom | Checks |
|---|---|
| EKS nodes do not join | Node group status, subnet routes, security groups, node IAM role, endpoint reachability and bootstrap logs. |
| Pod Pending | `kubectl describe pod`; inspect capacity, taints, affinity, PVCs and scheduler events. |
| ImagePullBackOff | Verify image URI/tag, ECR permissions and image architecture. |
| Probe failures | Check logs, port, path, startup time and service targetPort. |
| Orders returns 503 | Check catalog pods, service endpoints, DNS, NetworkPolicy and orders logs. |
| HPA metrics unknown | Verify Metrics Server and container resource requests. |
| Terraform drift | Run `terraform plan`; reconcile code and state deliberately rather than blindly applying. |

Useful commands:
```bash
kubectl get pods -A
kubectl describe pod <pod> -n microservices
kubectl logs deploy/orders -n microservices
kubectl get endpoints -n microservices
kubectl top pods -n microservices
kubectl get events -n microservices --sort-by=.lastTimestamp
terraform plan
```