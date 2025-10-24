# 🗺️ Mapbox Static Map Generator

`mapbox.py` は、[Mapbox Static Images API](https://docs.mapbox.com/api/maps/static-images/) を利用して
**地名または座標から静的な地図画像 URL を生成する CLI ツール** です。

地名を指定すると自動で緯度経度を検索し、ズーム・傾斜・回転・スタイル・画像サイズなどを柔軟に調整できます。

---

## 🚀 主な機能

- 住所・地名から緯度経度を自動取得
- ズーム・傾斜・回転を自由に指定
- 地図スタイル（light / dark / outdoors / satellite / streets）を選択
- 出力画像サイズを変更（最大 1280×1280）
- デバッグモードで API レスポンスを表示

---

## 🧩 インストール方法

### 1. リポジトリをクローン

```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
```

※ `<your-username>` と `<your-repo-name>` は適宜置き換えてください。

### 2. 依存パッケージをインストール

```bash
pip install requests
```

または `requirements.txt` を使う場合：

```bash
pip install -r requirements.txt
```

### 3. Mapbox Access Token を設定

Mapbox のアカウントで Access Token を取得し、環境変数に設定します。

macOS / Linux:
```bash
export MAPBOX_ACCESS_TOKEN="pk.xxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
```

Windows PowerShell:
```powershell
setx MAPBOX_ACCESS_TOKEN "pk.xxxxxxxxxxxxxxxxxxxxx"
```

---

## 🧭 使い方（概要）

基本コマンド:
```bash
python mapbox.py "LOCATION"
```

`LOCATION` は地名や住所の文字列（例: `"Tokyo Tower"`）。
緯度・経度を直接使う場合は `--lat` と `--lon` を指定します。

---

## ⚙️ コマンドライン引数

```
usage: mapbox.py [-h] [--lat LAT] [--lon LON]
                 [--style {light-v10,dark-v10,outdoors-v11,satellite-streets-v11,streets-v12}]
                 [--zoom ZOOM] [--bearing BEARING] [--pitch PITCH]
                 [--width WIDTH] [--height HEIGHT] [--debug]
                 location
```

- `location` : 地名または住所（例: `Tokyo Tower`） — **必須**
- `--lat` / `--lon` : 緯度 / 経度（指定するとジオコーディング検索はスキップ）
- `--style` : 地図スタイル（`light-v10`, `dark-v10`, `outdoors-v11`, `satellite-streets-v11`, `streets-v12`） — デフォルト `light-v10`
- `--zoom` : ズームレベル（0–22） — デフォルト `10`
- `--bearing` : 回転角度（度） — デフォルト `0`
- `--pitch` : 傾斜角（0–60） — デフォルト `0`
- `--width` / `--height` : 出力画像サイズ（px、最大1280） — デフォルト `800x600`
- `--debug` : デバッグ出力を有効化（API レスポンスなどを表示）

---

## 🧾 実行例

### 地名から自動検索（デフォルト設定）
```bash
python mapbox.py "Tokyo Tower"
```

出力例:
```
[INFO] Found: Tokyo Tower, Minato City, Tokyo, Japan (35.6586, 139.7454)

Map preview URL:
https://api.mapbox.com/styles/v1/mapbox/light-v10/static/139.7454,35.6586,10,0,0/800x600?access_token=pk.xxxxx
```

### 座標を直接指定
```bash
python mapbox.py "My Point" --lat 35.6895 --lon 139.6917 --zoom 12 --style dark-v10
```

### スタイル・傾斜・回転を指定
```bash
python mapbox.py "Tokyo Station" --style satellite-streets-v11 --zoom 14 --pitch 30 --bearing 15
```

### 画像サイズを変更
```bash
python mapbox.py "Kyoto" --width 1024 --height 768
```

### デバッグモードで API レスポンスを確認
```bash
python mapbox.py "Osaka" --debug
```

---

## 🧱 推奨リポジトリ構成

```
mapbox-static-map/
├── mapbox.py
├── README.md
└── requirements.txt
```

`requirements.txt` の例:
```
requests>=2.25.0
```

---

## 📌 実装上の注意

- Mapbox の静的イメージ API は座標の順序が `longitude,latitude`（経度,緯度）です。
- トークンが無いと 401 エラーになります。環境変数 `MAPBOX_ACCESS_TOKEN` を必ず設定してください。
- 出力されるのは静的画像の **URL** です。直接画像をファイル保存したい場合は `--save` オプションを追加する機能を検討してください（将来追加予定）。

---

## ライセンス

MIT License
© 2025 Your Name

---

## 💡 将来の拡張案

- `--save <filename>` : 生成した地図画像を自動でダウンロード・保存
- `--marker` : 指定座標にピンを置くオプション
- `--html` : ブログや note 用に `<img>` タグを出力
- GUI フロントエンド（Streamlit 等）

---

Made with ❤️ using [Mapbox](https://www.mapbox.com/)
