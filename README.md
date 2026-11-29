# Group 4 Mini Project：N4/PFCP 介面防護

NTHU 115-1 Next Generation Mobile Networks　第 4 組（林祐陞、葉力誠、高銘佑）

把 Open5GS 的 UPF 拆到第二台 VM，讓 N4（PFCP，UDP 8805）真的走在網路上，然後一層一層加防護並量測代價：

| 階段 | 環境 | 負責 |
|---|---|---|
| P0 | 拆分後、沒有防護（基準線） | 林祐陞 |
| P1 | + nftables 來源白名單 | 葉力誠 |
| P2 | + IPsec 保護 N4 | 林祐陞 |
| P3 | + IPsec 也保護 N3 | 林祐陞 |
| — | PFCP 監控程式（全程） | 葉力誠 |
| — | 量測、圖表、簡報與報告彙整 | 高銘佑 |

## 拓撲

```
VM-CP  192.168.56.10  AMF、SMF 等、srsenb、srsue（ens37）
   │  N4 PFCP 8805 / N3 GTP-U 2152      LAN segment「N4-net」192.168.56.0/24
VM-UP  192.168.56.20  只跑 UPF、ogstun 10.45.0.1/16、NAT → N6（ens33）
VM-OBS 192.168.56.30  未授權主機（Kali），送測試封包
```

VM 帳號密碼與匯入方式見 `group4_架構與分工說明.pdf`（雲端硬碟）與說明書。

## 目錄

```
configs/
  vm-cp/   smf.yaml.diff  amf.yaml.diff  enb.conf.diff  90-n4.conf      ← P0 已套用
  vm-up/   upf.yaml.diff  upf-nat.nft  90-n4.conf                     ← P0 已套用
           n4guard.nft（P1 初版）
  common/  ipsec.conf（P2/P3）  ipsec.secrets.example
deploy/    p1.sh p2.sh p3.sh：從 P0 映像套用到各階段（待寫，見 deploy/README.md）
scripts/   p0_check.sh   檢查 VM 是否在 P0 狀態
           ue_up.sh      VM-CP 一鍵啟動 srsenb + srsue
           kill_pdu.sh   從 SBI 釋放 PDU Session（Lab 2 的 kill-pdu）
           pfcp_monitor.py  pfcp_rtt.py  attach_bench.sh（說明書版本）
data/      P0/ P1/ P2/ P3/  正式數據
docs/      changes.md（環境變更）  challenges.md  measure.md  p0_pfcp.md
```

## 快速開始（匯入 VM 之後）

```bash
# 兩台各跑一次，全部 [OK] 才繼續
git clone https://github.com/sheng411/open5gs_project.git && cd open5gs_project
bash scripts/p0_check.sh
# VM-CP：讓 UE 上網
bash scripts/ue_up.sh
```

## 規則

- **這個 repo 是公開的**：PSK（`ipsec.secrets`）、pcap、VM 檔案都不要 commit（`.gitignore` 已擋）。
- 每個人的 VM 是獨立副本；改了什麼都寫成 repo 裡的檔案，並記在 `docs/changes.md`。
- 一次只加一層（P1 → P2 → P3），改 VM 前先拍快照。
- 正式數據只在林祐陞的電腦上量，放 `data/Px/`。
