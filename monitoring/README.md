# Monitoring

This project uses Prometheus and Grafana as the observability learning path. For a cluster installation, use the Prometheus Community `kube-prometheus-stack` Helm chart after the cluster is provisioned:

```bash
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo update
helm upgrade --install monitoring prometheus-community/kube-prometheus-stack \
  --namespace monitoring --create-namespace
```

Access Grafana locally with a port-forward:

```bash
kubectl -n monitoring port-forward svc/monitoring-grafana 3000:80
```

Retrieve the initial admin password using the chart's documented Kubernetes Secret name/key for the installed chart version. Do not commit the password or expose Grafana publicly.

Recommended dashboards/alerts to explore:
- Node CPU, memory, disk pressure and pod capacity.
- Pod restarts, unavailable replicas and deployment rollout status.
- Container CPU throttling and memory working set.
- API request rate, latency and 5xx response rate (application metrics are a future enhancement).

The sample Python services currently expose health endpoints, not Prometheus application metrics. Add instrumentation before claiming application-level RED metrics.