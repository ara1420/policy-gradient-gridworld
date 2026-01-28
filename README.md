# Policy Gradient Learning on Grid World Environment

## 概要

このプロジェクトは、REINFORCE アルゴリズム（方策勾配法）を使用して、カスタム `grid_world` 環境でエージェントを訓練するものです。エージェントはグリッド上のチーズ（報酬）をゴールとして学習します。

## 主な特徴

- **アルゴリズム**: REINFORCE（エピソード単位の方策勾配）
- **ネットワーク**: シンプルな 2 層 MLP（入力 225 → 隠れ層 200 → 出力 4 アクション）
- **報酬シェーピング**: マンハッタン距離に基づく段階的ボーナス + ゴール到達報酬
- **最適化**: RMSprop（簡易実装）
- **実験管理**: ヘッドレス学習、軌跡ログ、自動分析・可視化

## 環境構築

### 必須パッケージ

```bash
pip install numpy pygame
```

### ディレクトリ構成

```
code/
  grid_world.py               # 環境実装
  policy_gradient.py          # ネットワークと学習
  main.py                     # GUI ランナー
  headless_training.py        # ヘッドレス実験ランナー
  analyze_and_visualize.py    # 結果分析と画像出力
  REPORT.md                   # 技術レポート
  images/
    agent.png, cheese.png, chip.png
  logs/
    traces_success.jsonl      # 成功エピソード軌跡
    traces_failure.jsonl      # 失敗エピソード軌跡
    summary.json              # 統計サマリー
    visuals/                  # 軌跡可視化画像
```

## クイックスタート

### ヘッドレス学習（推奨）

```bash
cd code
python headless_training.py
```

実行後、エピソードごとの報酬ログと軌跡が `logs/` に保存されます。

### 分析と可視化

```bash
cd code
python analyze_and_visualize.py
```

結果の統計（成功率、平均ステップ等）と軌跡画像が出力されます。

### GUI 実行（Pygame）

```bash
cd code
python main.py
```

Pygame ウィンドウでリアルタイムに学習を可視化します（時間がかかります）。

## 実験結果

短期試験（120 エピソード）：

```
total_episodes: 120
success_count: 1
success_rate: 0.00833 (約 0.83%)
success_mean_steps: 200
success_mean_reward: 14.0
```

詳細は [REPORT.md](code/REPORT.md) を参照してください。

## ハイパーパラメータ

主要な学習パラメータ（`policy_gradient.py` より）：

| パラメータ | 値   | 説明                      |
|-----------|------|--------------------------|
| gamma     | 0.99 | 割引率                    |
| lr        | 1e-3 | 学習率（RMSprop）        |
| decay     | 0.99 | RMSprop 減衰係数          |
| batch_sz  | 5    | バッチ更新の頻度          |
| epsilon   | 0.6  | 初期ε-greedy 探索率      |

報酬シェーピング（`grid_world.py` より）：

- **近づきボーナス**: +0.5（前ステップより距離が短い）
- **距離増加ペナルティ**: -0.1（距離が広がった）
- **ステップペナルティ**: -0.02（ショートカット励励）
- **ゴール到達報酬**: +10.0

## コード構成

### `policy_gradient.py`

REINFORCE アルゴリズムの実装：

- `network`: ネットワーク定義、forward/backward
- `RMSProp`: 簡易最適化器
- `SoftmaxWithLoss`: 出力層とロス計算
- `FullyConnected` / `ReLu`: 層実装

### `grid_world.py`

グリッド環境：

- `get_map_data()`: 15x15 マップ定義
- `step()`: 報酬シェーピングを含むステップ処理
- `reset()`: エピソード初期化
- `render()`: Pygame 描画

### `headless_training.py`

ヘッドレス実験：

- 複数エピソード実行
- 軌跡を JSONL で保存（成功・失敗を分離）
- epsilon 線形減衰

### `analyze_and_visualize.py`

結果分析：

- JSONL ログ読み込み
- 統計計算（成功率、平均ステップ等）
- Pygame で軌跡を PNG に描画

## 今後の改善案

1. **成功率向上**
   - エピソード数を 1,000 以上で再学習
   - 報酬パラメータの細調整
   - ネットワークの深さ/幅を増加

2. **学習安定化**
   - Actor-Critic 手法の導入
   - Advantage 計算の改善
   - 複数ランのアンサンブル

3. **デバッグと可視化**
   - 成功軌跡のクラスタリング
   - 学習曲線（エピソード vs 報酬）の詳細プロット
   - 方策ヒートマップ

## 技術レポート

詳細な手法説明、実装変更、考察は [REPORT.md](code/REPORT.md) を参照してください。

## ライセンス

MIT License

## 作成日

2026-01-28
