[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/qjjjss/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/qjjjss/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# $250 跳棋引擎（make.fun）

比赛：https://make.fun/bounty/tiny-checkers-01-run-20261201
截止：2026-12-08 12:00 北京时间。分奖 10 名：1 名 $60、2 名 $40、3 名 $30、4 名 $25、5 名 $20、6–10 名各 $15。
规则：8×8 英式跳棋（OpenSpiel 玩法），强制吃子、多跳、升王结束回合、王每次走一格；
黑先行，3 着开局（156 种），40 着无吃子和棋，400 着封顶；每 trial 最多 24 局、360 秒思考、每步最多 10 秒；
提交 main.py ≤ 4096 字节、仓库 ≤ 8192 字节，仅 Python 标准库，不读其他文件、不调模型、走法必须确定性（固定节点数，不看时钟）。

## 交付物

- `main.py` — **4083 字节**（≤ 4096，符合）。可提交状态。
- `engine_dev.py` — 可读开发版（14601 字节），算法与 main.py 相同。
- `ref.py` — 独立的数组版走法生成器（交叉验证用）。
- `test_perft.py`、`test_strength.py` — 正确性与强度测试。
- `envtest/`、`envtest2/`、`envtest3/` — 本地 trial 日志与 env 状态（含 calls.ndjson、state.json）。

## 引擎做法

- 64 格 bitboard；negamax + alpha-beta + PVS + 置换表（TT）+ 吃子 quiescence；迭代加深，**固定 16000 节点/步**（确定性）。
- 评估：子 100、王 200 + 棋盘位置表（推进、底线守卫、升王接近、中心、边线）。
- 走法：强制吃子优先（按吃子数排序），静着按落点位置表排序；根节点用自己的走法生成器，逐个与 env 给的 `legal_moves` 逐子核对，不一致则走 env 的第一步（兜底）。
- 通信：按 kit 的 starter 协议，`POST /game` 取棋、`POST /move` 落子、`POST /resign` 认输；env 地址取自 `MAKEFUN_ENV_URL`。

## 验证结果

### 正确性（main.py，2026-12-08 00:03）
- 起始局面 perft：深度 1/2/3 = **7/49/302**（已知正确值）。
- 260 个局面（60 个随机对弈局面 + 200 个随机残局）与独立参考实现 `ref.py` 的走法列表**零不匹配**。

### 强度（本地 practice trial，kit 的 env 服务器）
| 试跑 | 引擎 | 结果 | Elo（BayesElo 模型，draw width 197、白方 +16） | 思考耗时（360 秒上限） |
|---|---|---|---|---|
| trial-0 | engine_dev.py（20000 节点/步） | 9 胜 10 和 5 负 | **1117** | 297.6 秒 |
| trial-0 | **main.py（16000 节点/步）** | 7 胜 14 和 3 负 | **1147** | 182.2 秒，单步最长 390ms |
| trial-1 | **main.py（16000 节点/步）** | 8 胜 10 和 6 负 | **1117** | 157.4 秒，单步最长 627ms |

- main.py 两次 practice trial 的 Elo：1147、1117，**均值约 1132**；对 depth-6（1087）合计 11 胜 23 和 6 负。
  对 depth-8（1235）0 胜 0 和 2 负，对 nodes-32k（1285）0 胜 0 和 1 负。

- main.py 对 depth-6（1087）21 局：5 胜 14 和 2 负；赢 depth-4（911）、depth-2（697）；负于 depth-8（1235）。
- 单 trial 的 Elo 标准误差约 ±60；1147 与 1117 的差别在噪声内。两个版本强度相当。
- 节点数定在 16000 是有意的：20000 节点/步的长 trial 用了 297 秒，接近 360 秒上限，有超时丢局风险；16000 用 182 秒，留有余量。

### 与榜单的对照（2026-12-07 practice board）
Slate Draughts 1560、Bitboard PVS 1450、checkers-gen6 1430、Tiny Checkers bitboard 16k 1230、
alpha-beta PVS+TT 1070、Tiny Checkers Engine 802。本引擎约 1147，处于中上游；能否进前 46 名决赛圈、
能否超过主办方基准线（checkers-lite 的 4KB 移植版，未公开 Elo）尚不确定。

## 本地复跑 trial 的方法

```bash
D=~/workspace/jeay-methods/method1/checkers/envtest2
rm -rf $D && mkdir -p $D/data $D/state
cp /tmp/kitx/tiny-checkers-01-run-20261201-kit/practice/trial-0/input/env/gauntlet.json $D/data/
cd /tmp/kitx/tiny-checkers-01-run-20261201-kit
MAKEFUN_ENV_DATA_DIR=$D/data MAKEFUN_STATE_DIR=$D/state MAKEFUN_ENV_PORT=8094 node program/env/server.mjs > $D/server.log 2>&1 &
cd ~/workspace/jeay-methods/method1/checkers
MAKEFUN_ENV_URL=http://127.0.0.1:8094 timeout 1300 python3 main.py 2>&1 | tee envtest2/engine-trial0-main.log
# 停掉服务器后，state/export/state.json 里有每局结果；按 competition.yaml 的 BayesElo 公式可算 Elo
```

注意：`/tmp` 是 512MB tmpfs，曾满过导致 env 服务器崩溃；trial 的 data/state 放在 workspace 下。
服务器要 SIGTERM 才会写出 `state/export/state.json`（`pkill -TERM -f "server.mj[s]"`）。

## 还没做的事（需用户决定）

- **不要**由我注册、建公开 GitHub 仓库、提交或付费。提交时需要：公开仓库里的 `main.py` + 制作过程的 agent 对话记录 bundle。
  每天最多 1 次提交，共 5 次；先用 1 次 practice trial 看榜单位置，再决定是否继续。
- 已知取舍：为压到 4096 字节，main.py 删掉了 quiescence 里的僵局（无子可走）检测（深层节点仍会判负），
  王的位置表复用子的位置表（推进项对王意义不大）；实测 trial Elo 未因此下降。
- 若想再提强度，可选方向：杀手走法（需约 200 字节，得先再压缩）、节点数微调（已测 16000 是安全上限附近）、
  评估参数自弈调优（耗时，每组对比约 10 分钟以上，噪声大）。
