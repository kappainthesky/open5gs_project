# deploy/

把一台剛從雲端匯入的 **P0 VM** 套用到各階段。每個腳本在 VM-CP、VM-UP 各跑一次，腳本依 `hostname` 判斷自己在哪一台。

| 腳本 | 內容 | 負責 | 狀態 |
|---|---|---|---|
| `p1.sh` | 安裝 `configs/vm-*/n4guard.nft` 到 `/etc/nftables.d/`，重新載入 nftables | 林祐陞（用葉力誠的 nft） | 待寫 |
| `p2.sh` | 安裝 `configs/common/ipsec.conf`（只有 conn n4）＋ `/etc/ipsec.secrets`，`ipsec restart` | 林祐陞 | 待寫 |
| `p3.sh` | 在 ipsec.conf 加上 conn n3，`ipsec restart` | 林祐陞 | 待寫 |

每做完一個階段，在 VMware 拍快照（`P1-allowlist`、`P2-ipsec-n4`、`P3-ipsec-n3`）。
