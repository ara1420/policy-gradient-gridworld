# Project Structure

```
mypuoro/
├── README.md                          # プロジェクト全体の説明・実行方法
├── .gitignore                         # Git 除外ファイル定義
│
└── code/
    ├── 【コア実装】
    │   ├── grid_world.py              # グリッド環境（報酬シェーピング含む）
    │   ├── policy_gradient.py         # REINFORCE ネットワーク（RMSprop 最適化）
    │   ├── main.py                    # GUI ランナー（Pygame）
    │
    ├── 【実験・分析】
    │   ├── headless_training.py       # ヘッドレス学習実行スクリプト（軌跡保存）
    │   ├── analyze_and_visualize.py   # 統計計算・PNG 軌跡出力
    │   └── REPORT.md                  # 技術レポート（手法・結果・考察）
    │
    ├── 【ダッシュボード】
    │   └── index.html                 # 結果可視化ウェブページ（ブラウザで開く）
    │
    ├── images/
    │   ├── agent.png
    │   ├── cheese.png
    │   └── chip.png
    │
    └── logs/
        ├── summary.json               # 統計サマリー
        ├── traces_success.jsonl       # 成功エピソード軌跡（JSONL）
        ├── traces_failure.jsonl       # 失敗エピソード軌跡（JSONL）
        └── visuals/
            ├── success_001.png        # 成功例の軌跡画像
            ├── failure_001.png        # 失敗例の軌跡画像
            └── ...
```

## ファイル説明

### コア実装

| ファイル | 役割 | 主要クラス/関数 |
|---------|------|-----------------|
| `grid_world.py` | 15×15 グリッド環境 | `grid_world` クラス（step, reset, render, 報酬シェーピング） |
| `policy_gradient.py` | REINFORCE アルゴリズム | `network` クラス（forward, backward, discount_rewards） |
| `main.py` | Pygame GUI | エピソード実行ループ、リアルタイム可視化 |

### 実験・分析

| ファイル | 役割 |
|---------|------|
| `headless_training.py` | 複数エピソード実行、軌跡を JSONL で自動保存 |
| `analyze_and_visualize.py` | ログ読み込み、統計計算、PNG 軌跡描画 |
| `REPORT.md` | 手法説明、実装変更、実験結果、考察、次の改善案 |

### ダッシュボード

| ファイル | 役割 |
|---------|------|
| `index.html` | ウェブダッシュボード（統計表示、軌跡画像ギャラリー、リンク） |

## 実行フロー

```
1. headless_training.py を実行
   → code/logs/ に軌跡（JSONL）と統計が生成される

2. analyze_and_visualize.py を実行
   → 軌跡を PNG 画像に変換
   → code/logs/summary.json に統計を保存

3. code/index.html をブラウザで開く
   → 結果を対話的に可視化
```

## 使用技術

- **言語**: Python 3.12
- **主要ライブラリ**: NumPy（計算）、Pygame（描画）
- **フロントエンド**: HTML5 + CSS3（ダッシュボード）
- **データ形式**: JSONL（ログ）、JSON（統計）、PNG（画像）

## 必須環境

```bash
pip install numpy pygame
```

## クイックコマンド

```bash
# ヘッドレス学習（約 2-5 分）
cd code
python headless_training.py

# 分析・可視化（数秒）
python analyze_and_visualize.py

# ダッシュボード表示
# ブラウザで code/index.html を開く
```

## ダッシュボード

生成後、ブラウザで以下の URL でアクセス可能：

```
file:///c:/Users/sumom/mypuoro/code/index.html
```

## 今後の拡張

- [ ] より大規模な実験（1,000+ エピソード）
- [ ] 報酬パラメータの自動グリッドサーチ
- [ ] Actor-Critic 手法の導入
- [ ] 学習曲線の詳細プロット（Matplotlib）
- [ ] GitHub Pages への自動デプロイ
