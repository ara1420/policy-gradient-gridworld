# GitHub への Push 手順

## 前置き

お使いのシステムに Git がインストールされていないため、以下の 2 つの方法を用意しました：

1. **Git をインストールして自動化** （推奨）
2. **GitHub Web UI を使用して手動公開** （今すぐ可能）

---

## 方法 A: Git をインストール して自動 Push（推奨）

### Step 1: Git をインストール

#### Windows 版 Git ダウンロード:
https://git-scm.com/download/win

ダウンロードして実行し、デフォルト設定でインストール。

### Step 2: インストール確認

```powershell
git --version
```

### Step 3: Git 設定

```powershell
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

### Step 4: GitHub リポジトリ作成

1. https://github.com/new にアクセス
2. **Repository name**: `policy-gradient-gridworld`
3. **Description**: `REINFORCE algorithm on grid world environment`
4. **Visibility**: Public
5. **Initialize with README**: チェック **OFF**（既にローカルで作成済み）
6. **Create repository** をクリック

### Step 5: ローカルリポジトリを初期化＆プッシュ

```powershell
cd c:\Users\sumom\mypuoro

# リポジトリ初期化
git init

# リモート追加（YOUR_USERNAME を自分のアカウント名に置き換え）
git remote add origin https://github.com/YOUR_USERNAME/policy-gradient-gridworld.git

# ブランチを main に設定
git branch -M main

# すべてのファイルをステージング
git add .

# コミット
git commit -m "Initial commit: Policy gradient implementation on grid world"

# プッシュ
git push -u origin main
```

### Step 6: GitHub 認証

初回プッシュ時、以下のいずれかで認証します：

#### 方法 1: Personal Access Token（推奨）

1. GitHub で https://github.com/settings/tokens にアクセス
2. **Generate new token** → **Generate new token (classic)**
3. スコープ: `repo` をチェック
4. **Generate token** をクリック
5. トークンをコピーしてメモ
6. PowerShell でプッシュ時に、パスワード欄にトークンを貼り付け

#### 方法 2: GitHub CLI

```powershell
# GitHub CLI をインストール
# https://cli.github.com/ からダウンロード

# ログイン
gh auth login

# プッシュ
git push -u origin main
```

---

## 方法 B: GitHub Web UI で手動アップロード（今すぐ可能）

### Step 1: GitHub で新規リポジトリを作成

1. https://github.com/new にアクセス
2. **Repository name**: `policy-gradient-gridworld`
3. **Public** を選択
4. **Create repository** をクリック

### Step 2: ファイルをアップロード

リポジトリページで **Add file** → **Upload files** をクリック。

以下のファイルをドラッグ&ドロップ：

```
mypuoro/
├── README.md
├── PROJECT_STRUCTURE.md
├── .gitignore
└── code/
    ├── grid_world.py
    ├── policy_gradient.py
    ├── main.py
    ├── headless_training.py
    ├── analyze_and_visualize.py
    ├── REPORT.md
    ├── index.html
    ├── images/
    │   ├── agent.png
    │   ├── cheese.png
    │   └── chip.png
    └── logs/
        ├── summary.json
        ├── traces_success.jsonl
        ├── traces_failure.jsonl
        └── visuals/
            ├── success_*.png
            └── failure_*.png
```

### Step 3: コミットメッセージを入力

```
Initial commit: Policy gradient implementation on grid world environment
```

**Commit changes** をクリック。

---

## リポジトリ公開後

### README をリポジトリトップに表示

GitHub は自動的にリポジトリトップで README.md を表示します。

### ダッシュボード (index.html) の公開

ダッシュボードを GitHub Pages として公開するには：

1. **Settings** → **Pages** に移動
2. **Branch**: `main`、**Folder**: `/code`
3. **Save** をクリック
4. 1-2 分後、以下の URL でダッシュボードが表示：

```
https://YOUR_USERNAME.github.io/policy-gradient-gridworld/index.html
```

---

## オススメリポジトリ構成

```
policy-gradient-gridworld/
├── README.md
├── PROJECT_STRUCTURE.md
├── .gitignore
├── code/
│   ├── grid_world.py
│   ├── policy_gradient.py
│   ├── main.py
│   ├── headless_training.py
│   ├── analyze_and_visualize.py
│   ├── REPORT.md
│   ├── index.html
│   ├── images/
│   └── logs/
```

---

## よくある質問

### Q1: Git インストール後、何をすればいい？

```powershell
cd c:\Users\sumom\mypuoro
git init
git config user.name "Your Name"
git config user.email "your@email.com"
git remote add origin https://github.com/YOUR_USERNAME/policy-gradient-gridworld.git
git branch -M main
git add .
git commit -m "Initial commit: Policy gradient on grid world"
git push -u origin main
```

### Q2: ダッシュボード (index.html) にアクセスできない

ローカルでは以下で確認可能：
```
file:///c:/Users/sumom/mypuoro/code/index.html
```

GitHub Pages として公開するには、[リポジトリ公開後](#リポジトリ公開後) の手順に従ってください。

### Q3: ファイルを修正したので、また Push したい

```powershell
cd c:\Users\sumom\mypuoro
git add .
git commit -m "Update: [修正内容]"
git push origin main
```

### Q4: logs/ の大きなファイルが含まれるが大丈夫？

`.gitignore` で以下が除外されています：
```
logs/*.jsonl
logs/visuals/*.png
```

ただし、既にコミットしたい場合は、手動で追加してください。

---

## サポート

- Git インストール: https://git-scm.com/
- GitHub: https://github.com
- GitHub Pages: https://pages.github.com/
- Git チュートリアル: https://git-scm.com/book/ja/v2

---

## まとめ

| 方法 | 手間 | 推奨度 |
|-----|------|--------|
| **方法 A (Git 自動化)** | 中程度（Git インストール必要） | ⭐⭐⭐⭐⭐ |
| **方法 B (Web UI)** | 小（今すぐ可能） | ⭐⭐⭐ |

今すぐ公開したい場合は **方法 B** を、継続的に更新予定なら **方法 A** をオススメします。
