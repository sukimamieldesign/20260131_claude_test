#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageDraw, ImageFont
import os
from datetime import datetime
import config

class TitleImageGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Note Title Image Generator")
        self.root.geometry("600x500")
        self.selected_image_path = None
        
        # フォントパスの確認
        if not os.path.exists(config.FONT_PATH):
            messagebox.showerror("エラー", f"フォントファイルが見つかりません: {config.FONT_PATH}")
            return
        
        self.setup_ui()
    
    def setup_ui(self):
        """UI レイアウト"""
        
        # 画像選択エリア
        frame_image = tk.Frame(self.root)
        frame_image.pack(pady=10, padx=10, fill=tk.X)
        
        tk.Label(frame_image, text="1. 画像を選択:").pack(side=tk.LEFT)
        tk.Button(frame_image, text="ファイルを選択", command=self.select_image).pack(side=tk.LEFT, padx=5)
        
        self.label_image_path = tk.Label(frame_image, text="未選択", fg="gray")
        self.label_image_path.pack(side=tk.LEFT, padx=5)
        
        # テキスト入力エリア
        tk.Label(self.root, text="2. テキストを入力（改行可能）:").pack(anchor=tk.W, padx=10, pady=(10, 0))
        
        frame_text = tk.Frame(self.root)
        frame_text.pack(pady=5, padx=10, fill=tk.BOTH, expand=True)
        
        scrollbar = tk.Scrollbar(frame_text)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.text_input = tk.Text(
            frame_text,
            height=10,
            width=50,
            yscrollcommand=scrollbar.set,
            wrap=tk.WORD
        )
        self.text_input.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.text_input.yview)
        
        # 生成ボタン
        tk.Button(
            self.root,
            text="画像を生成",
            command=self.generate_image,
            bg="green",
            fg="white",
            height=2
        ).pack(pady=10, padx=10, fill=tk.X)
    
    def select_image(self):
        """ファイルピッカーで画像を選択"""
        file_path = filedialog.askopenfilename(
            initialdir=os.path.expanduser("~/ダウンロード"),
            filetypes=[("Image files", "*.png *.jpg *.jpeg"), ("All files", "*.*")]
        )
        
        if file_path:
            self.selected_image_path = file_path
            filename = os.path.basename(file_path)
            self.label_image_path.config(text=filename, fg="black")
    
    def get_line_count(self, text):
        """改行コード数から行数を計算"""
        return text.count('\n') + 1
    
    def calculate_text_size(self, text, font_size):
        """テキストが bbox 内に収まるかを判定"""
        try:
            font = ImageFont.truetype(config.FONT_PATH, font_size)
            
            # 仮の画像でテキストサイズを測定
            dummy_img = Image.new('RGB', (1, 1))
            draw = ImageDraw.Draw(dummy_img)
            
            # マルチラインテキストの bounding box を取得
            bbox = draw.multiline_textbbox(
                (0, 0),
                text,
                font=font,
                spacing=0
            )
            
            width = bbox[2] - bbox[0]
            height = bbox[3] - bbox[1]
            
            return width, height
        except Exception as e:
            print(f"Error calculating text size: {e}")
            return None, None
    
    def find_optimal_font_size(self, text):
        """1pt ずつ縮小して、最適なフォントサイズを見つける"""
        line_count = self.get_line_count(text)
        
        for font_size in range(config.FONT_SIZE_START, config.FONT_SIZE_MIN - 1, -1):
            width, height = self.calculate_text_size(text, font_size)
            
            if width is None:
                continue
            
            # 幅が収まったか、高さがマージン内に収まるかを確認
            max_height = config.OUTPUT_HEIGHT - config.TEXT_MARGIN_TOP - config.TEXT_MARGIN_BOTTOM
            
            if width <= config.TEXT_MAX_WIDTH and height <= max_height:
                return font_size
        
        return config.FONT_SIZE_MIN
    
    def generate_image(self):
        """画像を生成"""
        
        # バリデーション
        if not self.selected_image_path:
            messagebox.showwarning("警告", "画像を選択してください")
            return
        
        text = self.text_input.get("1.0", tk.END).strip()
        if not text:
            messagebox.showwarning("警告", "テキストを入力してください")
            return
        
        try:
            # 左側の画像を読み込んで、縦横比を保持してリサイズ
            left_img = Image.open(self.selected_image_path)
            
            # 有効な高さ（上下マージン考慮）
            available_height = config.OUTPUT_HEIGHT - config.IMAGE_MARGIN_TOP - config.IMAGE_MARGIN_BOTTOM
            
            # 縦横比を保持してリサイズ
            left_img.thumbnail((config.LEFT_WIDTH, available_height), Image.Resampling.LANCZOS)
            
            # リサイズ後の画像サイズ
            img_width, img_height = left_img.size
            
            # 左側の背景を青で作成
            left_bg = Image.new('RGB', (config.LEFT_WIDTH, config.OUTPUT_HEIGHT), config.BG_COLOR)
            
            # 画像を右端に配置（右端が 624px = 640 - 16）
            img_x = config.LEFT_WIDTH - img_width - config.TEXT_MARGIN_LEFT
            img_y = config.IMAGE_MARGIN_TOP
            
            left_bg.paste(left_img, (img_x, img_y))
            
            # 背景画像を作成（コバルトブルー）
            right_bg = Image.new('RGB', (config.RIGHT_WIDTH, config.OUTPUT_HEIGHT), config.BG_COLOR)
            
            # 最適なフォントサイズを計算
            optimal_font_size = self.find_optimal_font_size(text)
            font = ImageFont.truetype(config.FONT_PATH, optimal_font_size)
            
            # テキストサイズを取得
            _, text_height = self.calculate_text_size(text, optimal_font_size)
            
            # テキストを上下中央に配置
            available_text_height = config.OUTPUT_HEIGHT - config.TEXT_MARGIN_TOP - config.TEXT_MARGIN_BOTTOM
            text_y = config.TEXT_MARGIN_TOP + (available_text_height - text_height) // 2
            text_x = config.TEXT_MARGIN_LEFT
            
            # 右側にテキストを描画
            draw = ImageDraw.Draw(right_bg)
            draw.multiline_text(
                (text_x, text_y),
                text,
                font=font,
                fill=config.FONT_COLOR,
                spacing=0
            )
            
            # 左右の画像を結合
            final_img = Image.new('RGB', (config.OUTPUT_WIDTH, config.OUTPUT_HEIGHT))
            final_img.paste(left_bg, (0, 0))
            final_img.paste(right_bg, (config.LEFT_WIDTH, 0))
            
            # ファイル名を生成（タイムスタンプ付き）
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_filename = f"title_image_{timestamp}.png"
            output_path = os.path.join(config.OUTPUT_DIR, output_filename)
            
            # 保存
            final_img.save(output_path)
            
            messagebox.showinfo("成功", f"画像を生成しました\n{output_path}")
            
        except Exception as e:
            messagebox.showerror("エラー", f"画像生成に失敗しました\n{str(e)}")

def main():
    root = tk.Tk()
    app = TitleImageGenerator(root)
    root.mainloop()

if __name__ == "__main__":
    main()
