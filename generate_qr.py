"""
イオンリカー碑文谷店 ワインQRコード生成スクリプト

設定：エラー訂正レベル H（30%まで破損許容）／box_size 12（大きめドット）
ブランドカラー（エンジ × クリーム）。
"""
import qrcode
from qrcode.constants import ERROR_CORRECT_H

# ─── 公開URL（GitHub Pages・本番運用URL） ───
BASE = "https://atsu-job.github.io/wine-qr-landing"

JOBS = [
    ("wine-guide-qr.png", f"{BASE}/wine-enjoy.html", "楽しみ方ガイド"),
    ("wine-mood-qr.png",  f"{BASE}/wine-mood.html",  "気分診断"),
]

FILL_COLOR = "#8B1A2B"  # エンジ
BACK_COLOR = "#FDF8F0"  # クリーム

for filename, url, label in JOBS:
    qr = qrcode.QRCode(
        version=None,                     # 自動でバージョン選択
        box_size=12,                      # ドット大きめ（読み取り精度UP）
        border=4,                         # 余白（quiet zone）4セル
        error_correction=ERROR_CORRECT_H, # エラー訂正最大（30%）
    )
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color=FILL_COLOR, back_color=BACK_COLOR)
    img.save(filename)
    print(f"✓ {filename:30s} [{label}] ← {url}")

print("\n完了しました。")
