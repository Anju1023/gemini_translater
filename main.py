import customtkinter as ctk
import os
import google.generativeai as genai
import threading

# --- 🎨 テーマ設定エリア（ここを変えるだけで色がかわるよ！）---
THEME_COLOR = {
    'bg': '#242424',  # アプリ全体の背景色（濃いグレー）
    'text_color': '#FFFFFF',  # 文字の色（白）
    'box_bg': '#3B3B3B',  # テキストボックスの背景色（ちょっと明るいグレー）
    'box_border': '#FF69B4',  # テキストボックスの枠線の色（ホットピンク！）
    'btn_bg': '#FF1493',  # ボタンの色（濃いピンクで目立たせる！）
    'btn_hover': '#C71585',  # ボタンにカーソルを乗せた時の色
    'btn_text': '#FFFFFF',  # ボタンの文字色
}

# フォント設定（WindowsならMeiryo UIが見やすいかも！）
MAIN_FONT = ('Meiryo UI', 16)
TITLE_FONT = ('Meiryo UI', 24, 'bold')
BTN_FONT = ('Meiryo UI', 18, 'bold')


class GeminiTranslator(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ウィンドウの設定
        self.title("Anju's Translator 💖")
        self.geometry('650x650')

        # 全体のテーマ設定（カスタムカラーを使うのでシステム設定は標準でOK）
        ctk.set_appearance_mode('Dark')

        # 背景色を強制適用
        self.configure(fg_color=THEME_COLOR['bg'])

        # API設定
        api_key = os.environ.get('GEMINI_API_KEY')
        if not api_key:
            print('APIキーがないよ！( ꒪⌓꒪)')
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-2.5-flash')

        self.create_widgets()

    def create_widgets(self):
        # メインフレーム（余白を作るため）
        self.main_frame = ctk.CTkFrame(self, fg_color='transparent')
        self.main_frame.pack(pady=20, padx=30, fill='both', expand=True)

        # タイトル
        self.label = ctk.CTkLabel(
            self.main_frame,
            text='✨ Gemini 翻訳 ✨',
            font=TITLE_FONT,
            text_color=THEME_COLOR['text_color'],
        )
        self.label.pack(pady=(0, 20))

        # --- 入力エリア ---
        self.input_label = ctk.CTkLabel(
            self.main_frame,
            text='English (英語)',
            font=MAIN_FONT,
            text_color='#AAAAAA',  # ちょっと薄くして見出しっぽく
            anchor='w',
        )
        self.input_label.pack(fill='x', pady=(0, 5))

        self.input_textbox = ctk.CTkTextbox(
            self.main_frame,
            height=150,
            font=MAIN_FONT,
            text_color=THEME_COLOR['text_color'],
            fg_color=THEME_COLOR['box_bg'],
            border_width=2,
            border_color=THEME_COLOR['box_border'],  # 枠線をつけてクッキリさせる！
            corner_radius=10,
        )
        self.input_textbox.pack(fill='x', pady=(0, 20))
        self.input_textbox.insert('0.0', 'Hello! I want to make a cute app.')

        # --- 翻訳ボタン ---
        self.translate_button = ctk.CTkButton(
            self.main_frame,
            text='翻訳スタート！ 🚀',
            command=self.start_translation_thread,
            font=BTN_FONT,
            height=60,  # ボタンを大きく！
            corner_radius=30,  # まん丸！
            fg_color=THEME_COLOR['btn_bg'],
            hover_color=THEME_COLOR['btn_hover'],
            text_color=THEME_COLOR['btn_text'],
        )
        self.translate_button.pack(fill='x', pady=10)

        # --- 出力エリア ---
        self.output_label = ctk.CTkLabel(
            self.main_frame,
            text='Japanese (日本語)',
            font=MAIN_FONT,
            text_color='#AAAAAA',
            anchor='w',
        )
        self.output_label.pack(fill='x', pady=(20, 5))

        self.output_textbox = ctk.CTkTextbox(
            self.main_frame,
            height=150,
            font=MAIN_FONT,
            text_color=THEME_COLOR['text_color'],
            fg_color=THEME_COLOR['box_bg'],
            border_width=0,  # 出力側はあえて枠線なしでスッキリ
            corner_radius=10,
        )
        self.output_textbox.pack(fill='x', pady=(0, 10))
        self.output_textbox.configure(state='disabled')

    def start_translation_thread(self):
        threading.Thread(target=self.translate_text).start()

    def translate_text(self):
        input_text = self.input_textbox.get('0.0', 'end').strip()
        if not input_text:
            return

        self.translate_button.configure(text='考え中... ( ˘꒳˘ )', state='disabled')

        try:
            prompt = (
                'あなたはフレンドリーな翻訳アシスタントです。以下の英語を自然な日本語に翻訳してください。\n'
                'マークダウン記法は使わず、プレーンテキストで出力してください。\n'
                '絵文字を少し交えて、明るい雰囲気で翻訳してください。\n\n'
                f'翻訳対象:\n{input_text}'
            )

            response = self.model.generate_content(prompt)
            translated_text = response.text

            self.output_textbox.configure(state='normal')
            self.output_textbox.delete('0.0', 'end')
            self.output_textbox.insert('0.0', translated_text)
            self.output_textbox.configure(state='disabled')

        except Exception as e:
            self.output_textbox.configure(state='normal')
            self.output_textbox.insert('0.0', f'エラー発生！( > <。)\n{e}')
            self.output_textbox.configure(state='disabled')

        self.translate_button.configure(text='翻訳スタート！ 🚀', state='normal')


if __name__ == '__main__':
    app = GeminiTranslator()
    app.mainloop()
