#!/bin/bash
# VM-CP：從 SBI 要求 SMF 釋放 PDU Session（等同 Lab 2 的 !kill-pdu），SMF 會經 N4 送出 PFCP Session Deletion。
# 用法：bash kill_pdu.sh [smContextRef，預設從 1 試到 5]
for ref in ${1:-1 2 3 4 5}; do
  code=$(curl -s -o /dev/null -w '%{http_code}' --http2-prior-knowledge -X POST \
    -H 'Content-Type: application/json' -d '{}' \
    http://127.0.0.4:7777/nsmf-pdusession/v1/sm-contexts/$ref/release)
  echo "smContextRef=$ref -> HTTP $code"
  [ "$code" = 204 ] && exit 0
done
exit 1
