# KritaBrushSelect

Kritaのブラシタグ選択とブラシ順次選択をショートカットで実現するプラグインです。

## 機能

- **タグ選択ショートカット**: 10個のタグにショートカットを割り当て、即座に切り替え
- **次/前のブラシ選択**: 現在のタグ内でブラシを順番に選択
- **タグ情報自動取得**: KritaのSQLiteデータベースからタグ情報を自動読み込み

## 動作要件

- Krita 5.2.2 以降
- macOS / Windows / Linux

## インストール方法

### 方法1: 手動インストール

1. `KritaBrushSelect`フォルダを以下にコピー:
   - **macOS**: `~/Library/Application Support/Krita/pykrita/`
   - **Windows**: `%APPDATA%\krita\pykrita\`
   - **Linux**: `~/.local/share/krita/pykrita/`

2. `actions/kritabrushselect.action`ファイルを以下にコピー:
   - **macOS**: `~/Library/Application Support/Krita/actions/`
   - **Windows**: `%APPDATA%\krita\actions\`
   - **Linux**: `~/.local/share/krita/actions/`

3. Kritaを再起動

4. **設定** → **Kritaを設定** → **Pythonプラグインマネージャ**で「Krita Brush Select」を有効化

5. Kritaを再度再起動

### 方法2: インストールスクリプト（macOS）

```bash
./install.sh
```

## ショートカットの設定

1. **設定** → **Kritaを設定** → **キーボードショートカット**を開く
2. 検索バーに「Krita Brush Select」と入力
3. 各アクションにショートカットを割り当て

## アクション一覧

| アクション | 説明 |
|----------|------|
| Select Tag 1 ~ 0 | タグ1〜10を選択 |
| Select Next Brush | 現在のタグ内で次のブラシを選択 |
| Select Previous Brush | 現在のタグ内で前のブラシを選択 |
| Refresh Tag List | タグ情報をデータベースから再読み込み |

## TourBoxとの連携

TourBoxを使用する場合の推奨設定:

- **ボタン**: タグ選択ショートカット（Select Tag 1〜10）
- **ノブ/ダイヤル**: 次のブラシ / 前のブラシ

## ライセンス

GPL-3.0-or-later
