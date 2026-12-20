#!/usr/bin/env bash
URL="https://istio-test.aws.rj-engineering.com/"
INTERVAL=3

while true; do
  ts=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
  # %{http_code} = código HTTP, %{time_total} = latencia total en segundos
  metrics=$(curl -sS -o /dev/null -D /tmp/istio_headers.txt \
    -w "%{http_code} %{time_total}" \
    --max-time 10 \
    "$URL" 2>&1) || metrics="ERR 0"

  code=$(echo "$metrics" | awk '{print $1}')
  time_s=$(echo "$metrics" | awk '{print $2}')
  upstream=$(grep -i '^x-envoy-upstream-service-time:' /tmp/istio_headers.txt | tr -d '\r' | awk '{print $2}')

  echo "$ts | HTTP $code | total=${time_s}s | upstream=${upstream:-n/a}ms"
  sleep "$INTERVAL"
done