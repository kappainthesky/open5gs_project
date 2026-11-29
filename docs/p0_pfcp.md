# P0 的 PFCP 基準（2026-11-30，在 VM-UP 的 ens37 擷取）

pcap 不進 repo（在群組／林祐陞電腦的 `mini_project/pcap/`）。以下是 tshark 解讀的摘要，對應說明書 4.3 的三個步驟。

訊息類型：1/2 Heartbeat、5/6 Association、50/51 Session Establishment、52/53 Session Modification、54/55 Session Deletion。

## 1. 重新啟動 SMF（`p0_assoc.pcap`）

| 時間 (s) | 來源 → 目的 | type |
|---:|---|---|
| 0.205 | 192.168.56.10 → 192.168.56.20 | 5 Association Setup Request |
| 0.205 | 192.168.56.20 → 192.168.56.10 | 6 Association Setup Response |
| 2.503 | .20 → .10 / .10 → .20 | 1 / 2 Heartbeat（UPF 發起） |
| 11.209 | .10 → .20 / .20 → .10 | 1 / 2 Heartbeat（SMF 發起） |

之後兩邊各自約每 11 秒一次 Heartbeat。

## 2. 啟動 gNB 與 UE（`p0_attach.pcap`）

| 時間 (s) | 來源 → 目的 | type | SEID |
|---:|---|---|---|
| 7.716 | .10 → .20 | 50 Session Establishment Request | 0x0 / 0x1 |
| 7.717 | .20 → .10 | 51 Session Establishment Response | 0x1 |
| 7.927 | .10 → .20 | 52 Session Modification Request | 0x1 |
| 7.928 | .20 → .10 | 53 Session Modification Response | 0x1 |

UE 拿到 10.45.0.2；同一段擷取中 N3 上有 19 個 GTP-U 封包（UE ping）。

## 3. kill-pdu（`p0_killpdu.pcap`）

在 VM-CP 用 `scripts/kill_pdu.sh` 呼叫 SMF 的 SBI（`POST /nsmf-pdusession/v1/sm-contexts/1/release`，HTTP 204）：

| 時間 (s) | 來源 → 目的 | type | SEID |
|---:|---|---|---|
| 4.916 | **192.168.56.10（合法 SMF）** → .20 | 54 Session Deletion Request | 0x1 |
| 4.916 | .20 → .10 | 55 Session Deletion Response | 0x1 |

UE 隨即斷網。重點：刪除指令的來源是合法的 SMF，所以 N4 的白名單與 IPsec 都擋不住從 SBI 進來的攻擊，只有監控看得到。
