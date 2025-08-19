import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib_fontja
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import mypack.wintk as wk


class GraphPlot(wk.ExWindow):
    def __init__(self):
        super().__init__("銅ベース情報",80,19)
        self.canvas = None  # canvasを初期化
        self.load_data()
        self.make_widget()
        self.run()
        
    def make_widget(self):
        """ウィジェットを作成・配置する"""
        # 表示年のセレクト
        self.locate(1,13)
        self.text_label("表示年：")
        self.locate(7,13)
        self.slct = self.select_box(self.select,5)
        self.slct.bind("<<ComboboxSelected>>", self.on_selected)

        # 変更要因の表示ボックス
        self.locate(1,14)
        self.scrl = self.scroll_box(80,6)
        self.scrolltext_insert("↑↑↑グラフをクリックすると、日付と変更要因が表示されます", self.scrl)
        self.locate(1,19)
        self.text_label("ソース：矢崎エナジーシステム株式会社　銅ベース情報　変動要因より　URL : https://www.yazaki-group.com/densen/support/copper-base/index.html",size=9)

        # 初期グラフの描画
        initial_year = int(self.slct.get())
        self.graph_plot(initial_year)

        self.fixed_size()
        self.protocol("WM_DELETE_WINDOW", self.on_closing) # 閉じるボタンのイベントを拾う
            
    def load_data(self):
        file_name = f"{os.getcwd()}/copper_data.csv"
        # input(file_name)
        """CSVからデータを読み込み、年のリストを作成する"""
        self.df_master = pd.read_csv(file_name,usecols=[0,1,2,3])
        self.select = sorted(list(set(self.df_master['年'])),reverse=True)

    def graph_plot(self,year):
        """指定された年のグラフを描画する"""
        # 既存のキャンバスがあれば破棄する
        if self.canvas:
            self.canvas.get_tk_widget().destroy()

        # データをフィルタリング
        q = f'年=={year}'
        self.df = self.df_master.query(q)
        self.df = self.df.sort_values("日付").reset_index(drop=True) # インデックスをリセット

        # Figureのサイズを計算
        graph_width_px = self.CW * 80
        graph_height_px = self.LH * 14 # 14行分の高さ
        dpi = 100 # 解像度
        fig_width_inch = graph_width_px / dpi
        fig_height_inch = graph_height_px / dpi

        # MatplotlibのFigureを作成
        self.fig = plt.figure(figsize=(fig_width_inch, fig_height_inch), dpi=dpi)
        ax = self.fig.add_subplot(1, 1, 1) # Axesオブジェクトを取得

        ax.set_title(f"{year}年の銅ベース推移")
        ax.set_xlabel("日付")
        ax.set_ylabel("銅ベース(万円/ｔ)")
        # 折れ線グラフ設定
        ax.plot(self.df.index, self.df["銅ベース"], marker='o', linestyle='-') # インデックスをx軸に
        ax.set_xticks(self.df.index) # x軸の目盛りをインデックスに設定
        ax.set_xticklabels(self.df["日付"], rotation=90, ha="right") # 目盛りラベルを日付に設定

        # キャンバスに収まるようにグラフを表示
        self.fig.tight_layout()

        # グラフの表示
        self.canvas = FigureCanvasTkAgg(self.fig, master=self)
        self.canvas.draw()

        # Canvasをtkinterウィジェットとして配置
        widget = self.canvas.get_tk_widget()
        # placeを使用して、グラフをウィンドウの(0,0)の位置に固定
        widget.place(x=20, y=10, width=graph_width_px, height=graph_height_px)

        # クリックイベントを有効化
        self.cid = self.fig.canvas.mpl_connect('button_press_event', self.on_click)

    def on_selected(self,event):
        year = int(self.slct.get())
        self.graph_plot(year)
        
        
    def on_click(self,event):
        # クリックがグラフ描画エリア内でなければ何もしない
        if not event.inaxes:
            return
        
        # event.xdata にクリックされた点のx座標が格納されている
        x_coord = event.xdata
        print(f"クリックされたx座標: {x_coord:.2f}")

        # クリックされたx座標に最も近いデータ点のインデックスを見つける
        index = int(round(x_coord))

        # インデックスがデータフレームの範囲内にあるか確認
        if 0 <= index < len(self.df):
            # インデックスを使って対応するデータを取得
            clicked_data = self.df.iloc[index]
            label_name = clicked_data["日付"]
            capper_rate = clicked_data["銅ベース"]
            detail_str = str(clicked_data['変更要因'])
            
            # 表示用に文字列を整形
            out_str = f"日付：{label_name}　銅ベース：{capper_rate}万円/ｔ\n"
            out_str += "-"*60 + "\n"
            out_str += detail_str.replace('/n', '\n')

            print(f"クリックされた項目名: {label_name}")
            print(f"変更要因: {out_str}")
            self.scrolltext_insert(out_str, self.scrl)

    def on_closing(self):
        """ウィンドウが閉じられるときに実行される関数"""
        print("ウィンドウが閉じられました。")
        self.quit()
        self.destroy()



if __name__ == '__main__':
    gp = GraphPlot()
