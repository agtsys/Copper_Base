# coding: utf-8
import tkinter as tk # Tkinterライブラリをインポートし、tkというエイリアスを付ける
import tkinter.ttk as ttk
from tkinter import scrolledtext as scrl
import tkinter.font as tkfont # Tkinterのフォントモジュールをインポートし、tkfontというエイリアスを付ける
import tkinter.messagebox as ms # Tkinterのメッセージボックスモジュールをインポートし、msというエイリアスを付ける
import platform as pf # OSの情報を取得するためにplatformライブラリをインポートし、pfというエイリアスを付ける


# tk.Tkクラスを継承したカスタムウィンドウクラス
class MyWindow(tk.Tk):
    # 定数定義
    LH = 30 # 行の高さ (Line Height)
    CW = 15 # 文字の幅（半角） (Character Width)
    MG = 20 # マージン (Margin)
    LP = 5 # 行間 (Line Padding)
    FS = 16 # フォントサイズ (Font Size)
    def __init__(self, title="My Custom Window", width=400, height=300):
        super().__init__()  # 親クラス(tk.Tk)のコンストラクタを呼び出す
        self.title(title)  # ウィンドウのタイトルを設定
        self.geometry(f"{width}x{height}")  # ウィンドウのサイズを設定 (例: "400x300")

    def run(self):
        """
        ウィンドウのイベントループを開始し、ウィンドウを表示します。
        """
        self.mainloop()

    def close(self):
        """
        ウィンドウを閉じます。
        """
        self.destroy()

    def fixed_size(self):
        """
        ウィンドウのサイズを固定し、ユーザーによるリサイズを禁止します。
        """
        self.resizable(False, False)

    def flex_size(self):
        """
        ウィンドウのサイズをユーザーが変更できるようにします。
        """
        self.resizable(True, True)

    def execute(self):
        """
        ウィンドウを最前面に表示する。
        """
        self.attributes("-topmost", True)
        self.attributes("-topmost", False)
        # self.lift()


# OSごとに適した日本語フォントを選択する関数
def get_jp_font():
    """
    実行環境のOSに応じて、適切な日本語フォント名を返します。
    """
    system = pf.system() # 現在のOS名を取得
    if system == "Windows":
        # 'Yu Gothic UI' がない環境を考慮し、より一般的に利用可能な 'Meiryo' を試します。
        # これでも文字化けする場合は、 return "MS Gothic" に変更してみてください。
        return "MSゴシック" # Windows環境ではMSゴシックを使用
    elif system == "Darwin":  # macOS
        return "Hiragino Sans" # macOS環境ではHiragino Sansを使用
    else:  # Linuxなど (Notoフォントのインストールを想定)
        return "Noto Sans CJK JP" # その他のOS（Linuxなど）ではNoto Sans CJK JPを使用

JP_FONT = get_jp_font() # 選択された日本語フォント名を取得し、定数JP_FONTに格納
print(f"Selected Font: {JP_FONT}") # 選択されたフォント名をコンソールに出力

# MyWindowクラスを継承した拡張ウィンドウクラス
class ExWindow(MyWindow):
    def __init__(self, title="My Custom Window", num_char=20, row=3):
        # ウィンドウの高さと幅を計算
        height = row * self.LH + 20 * 2 + self.LP * ( row - 1 ) # 行の高さ、上下のマージン、行間を考慮
        width = num_char * self.CW + self.MG * 2 # 文字数と左右のマージンを考慮
        super().__init__(title, width, height) # 親クラス(MyWindow)のコンストラクタを呼び出す

        # フォントオブジェクトを作成し、インスタンス変数として保持
        self.jp_font = tkfont.Font(family=JP_FONT, size=self.FS, weight="bold") # 日本語フォント、サイズ、太さを指定

    # オブジェクト配置位置設定
    def locate(self,x=1,y=1):
        """
        GUI部品を配置する基準位置を設定します。
        x, yは論理的なグリッド位置で、ピクセル座標に変換されます。
        """
        x -= 1 # 1から始まる座標を0から始まるインデックスに変換
        y -= 1 # 1から始まる座標を0から始まるインデックスに変換
        self.x = self.MG + x * self.CW # x座標をマージンと文字幅に基づいて計算
        self.y = self.MG + y * self.LH + self.LP * y # y座標をマージン、行の高さ、行間に基づいて計算

    # ラベル配置
    def text_label(self,out_str,color="black",size=15): # num引数は後方互換性のために残します
        """
        指定された文字列を表示するラベルを配置します。
        """
        self.jp_font = tkfont.Font(family=JP_FONT, size=size, weight="bold") # 日本語フォント、サイズ、太さを指定
        # フォントに基づいてテキストの実際の描画幅をピクセル単位で計算
        txt_width = self.jp_font.measure(out_str)
        label = tk.Label(self, text=f"{out_str}", # 表示するテキストを設定
                        font=(self.jp_font,size,"bold"), #"# フォントオブジェクトを指定
                        anchor="w", # テキストを左寄せに設定 (west)
                        fg=color) # 文字色を設定
        label.place(x=self.x,y=self.y,width=txt_width,height=self.LH) # 計算された位置とサイズで配置
        self.jp_font = tkfont.Font(family=JP_FONT, size=self.FS, weight="bold") # 日本語フォント、サイズ、太さを指定
        return label # 作成したラベルオブジェクトを返す

    # テキストボックス配置
    def txt_box(self, num_char=10):
        """
        テキスト入力用のエントリーウィジェット（テキストボックス）を配置します。
        """
        # Entryウィジェットのフォントも統一
        tbox = tk.Entry(self, font=self.jp_font) # フォントを設定したエントリーウィジェットを作成
        tbox.place(x=self.x,y=self.y,width=num_char*self.CW,height=self.LH) # 計算された位置とサイズで配置
        return tbox # 作成したテキストボックスオブジェクトを返す

    def select_box(self,slct_list, num_char=10, state_mode="readonly"):
        slc_box = ttk.Combobox(state=state_mode ,
                               font=self.jp_font) # フォントを設定したエントリーウィジェットを作成
        slc_box["values"] = (slct_list)
        slc_box.current(0)
        slc_box.place(x=self.x,y=self.y,width=num_char*self.CW,height=self.LH) # 計算された位置とサイズで配置
        return slc_box

    def scroll_box(self,width_int=40,height_int=3, #state_mode="disabled",
                   wrap=tk.WORD):
        scrl_box = scrl.ScrolledText(font=self.jp_font, #state=state_mode,
                                     wrap=wrap)
        scrl_box.place(x=self.x,y=self.y,
                       width=width_int*self.CW,
                       height=self.LH*height_int) # 計算された位置とサイズで配置
        return scrl_box
    
    # テキストボックスに文字列を配置
    def tbox_insert(self,str,tbox):
        """
        指定されたテキストボックスに文字列を挿入します。
        既存の文字列は削除されます。
        """
        tbox.delete(0,tk.END) # テキストボックスの現在の内容をすべて削除
        tbox.insert(tk.END,str) # テキストボックスの末尾に指定された文字列を挿入

    # スクロールボックスに文字を挿入
    def scrolltext_insert(self,str,scrl):
        """
        指定されたテキストボックスに文字列を挿入します。
        既存の文字列は削除されます。
        """
        # print(str)
        # input()
        scrl.delete("1.0",tk.END) # テキストボックスの現在の内容をすべて削除
        scrl.insert(tk.END,str) # テキストボックスの末尾に指定された文字列を挿入

    # パスワード入力テキストボックス配置
    def pass_box(self, num_char=10):
        """
        パスワード入力用のエントリーウィジェットを配置します。
        入力内容は'*'でマスクされます。
        """
        tbox = tk.Entry(self, font=self.jp_font,
                        show="*") # 入力内容を'*'で表示
        tbox.place(x=self.x,y=self.y,width=num_char*self.CW,height=self.LH) # 計算された位置とサイズで配置
        return tbox # 作成したパスワードボックスオブジェクトを返す

    # ボタンの配置　ここでは、クリックのイベント等の設定はできないので、
    # 呼び出し側で、bindで定義する
    def button(self,text_str):
        """
        指定されたテキストを表示するボタンを配置します。
        イベントハンドリングは別途bindメソッドなどで行う必要があります。
        """
        # フォントに基づいてテキストの実際の描画幅を計算し、左右に余白を追加
        txt_width = self.jp_font.measure(text_str) + 20
        btn = tk.Button(self,
                        font=self.jp_font, # フォントオブジェクトを指定
                        text=text_str) # ボタンに表示するテキストを設定
        btn.place(x=self.x,y=self.y,width=txt_width,height=self.LH) # 計算された位置とサイズで配置
        return btn # 作成したボタンオブジェクトを返す

    def massege_lbl(self,out_str,lbl):
        """
        既存のラベルウィジェットのテキストを更新します。
        """
        lbl["text"] = f"{out_str}" # ラベルのテキストを更新
        #ms.showinfo(win_title,out_str) # こちらはメッセージボックスを表示するもので、コメントアウトされている

# メイン処理
if __name__ == "__main__":
    #app = MyWindow("私のカスタムTkinterウィンドウ", 600, 400) # カスタムウィンドウのインスタンスを作成 (MyWindowの例、コメントアウト)
    app = ExWindow("私のカスタムTkinterウィンドウ", 30, 3) # ExWindowのインスタンスを作成 (タイトル、文字数、行数を指定)
    app.fixed_size() # ウィンドウサイズを固定
    app.locate(1,2) # 座標(1,2)に移動
    tbox = app.text_label("test") # "test"というテキストラベルを配置 (ここではtboxという変数名だが、実際はラベルオブジェクト)
    app.locate(5,2) # 座標(5,2)に移動
    app.txt_box(20) # 20文字幅のテキストボックスを配置
    
    app.run() # イベントループを開始し、ウィンドウを表示