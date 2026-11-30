#!/bin/bash
set -e
IMAGE="$1"
export KUBECONFIG=/etc/rancher/k3s/k3s.yaml

kubectl wait --for=condition=Ready node --all --timeout=180s
kubectl cluster-info
kubectl get nodes

kubectl create secret generic bababui-env --from-env-file=/opt/bababui/.env \
  --dry-run=client -o yaml | kubectl apply -f -

if kubectl get deployment web-project > /dev/null 2>&1; then
  kubectl set image deployment/web-project web-project="$IMAGE"
  kubectl rollout restart deployment/web-project
else
  kubectl create deployment web-project --image="$IMAGE" --port=3000
  kubectl set env deployment/web-project --from=secret/bababui-env
fi

if ! kubectl get service web-project > /dev/null 2>&1; then
  kubectl expose deployment web-project --type=NodePort --port=80 --target-port=3000
  kubectl patch service web-project -p '{"spec":{"ports":[{"port":80,"targetPort":3000,"nodePort":30080}]}}'
fi

kubectl scale deployment web-project --replicas=3
kubectl rollout status deployment/web-project --timeout=300s

kubectl get pods -o wide
kubectl get deployments
kubectl get services
