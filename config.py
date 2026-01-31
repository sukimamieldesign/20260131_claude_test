# ============================================
# Note Title Image Generator - Configuration
# ============================================

# 画像サイズ（px）
OUTPUT_WIDTH = 1280
OUTPUT_HEIGHT = 670

# 左右の分割
LEFT_WIDTH = OUTPUT_WIDTH // 2   # 640
RIGHT_WIDTH = OUTPUT_WIDTH // 2  # 640

# 背景色（右側のコバルトブルー）
BG_COLOR = (0, 74, 173)  # #004aad

# フォント設定
FONT_PATH = "./BIZUDPGothic-Bold.ttf"  # 相対パス（スクリプトと同じフォルダ）
FONT_NAME = "BIZ UDPGothic"
FONT_COLOR = (255, 255, 255)  # 白
FONT_SIZE_START = 256  # 最大フォントサイズ（ここから1ptずつ縮小）
FONT_SIZE_MIN = 24   # 最小フォントサイズ

# テキスト配置（右側）
TEXT_MARGIN_LEFT = 16    # 左マージン（右半分の左端からの距離）
TEXT_MARGIN_RIGHT = 40   # 右マージン
TEXT_MARGIN_TOP = 40     # 上マージン
TEXT_MARGIN_BOTTOM = 40  # 下マージン

# テキスト有効幅
TEXT_MAX_WIDTH = 584  # 640 - 16 - 40

# 画像配置（左側）
IMAGE_MARGIN_TOP = 8     # 上マージン
IMAGE_MARGIN_BOTTOM = 8  # 下マージン

# テキスト折り返し設定
AUTO_SHRINK = True  # 自動縮小 ON

# 出力先
OUTPUT_DIR = "/home/sukima/ダウンロード"
