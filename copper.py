import requests as rq
from bs4 import BeautifulSoup
from datetime import datetime as dt
import re

def copper_base_csv():
    url = "https://www.yazaki-group.com/densen/support/copper-base/index.html"

    year_list = []
    date_list = []
    head_list = []
    detail_list = []

    #ホームページの情報が入っているオブジェクト
    res_d = rq.get(url)

    #HTML言語を解析できる型を作成
    res = BeautifulSoup(res_d.text,"html.parser")

    pt = r'<p>(?P<year>\d{4})<br/>'
    pt2 = r'<span>(?P<month>\d{2}).(?P<day>\d{2})</span>'
    change_day = res.find_all(["div"],class_="el-date-block__date")
    for val in change_day:
        date_str = str(val.find("p"))
        # print(date_str)
        # input()
        # pt = r'(/d{4})<br/><span>(/d{2}).(/d{2})'
        match = re.search(pt,date_str)
        if match:
            y_str = match.group('year')
            # print(f"年: {match.group('year')}")

        date_str = str(val.find("span"))
        # print(date_str)
        # input()
        match = re.search(pt2,date_str)
        if match:
            m_str = match.group('month')
            # print(f"月: {match.group('month')}")
            d_str = match.group('day')
            # print(f"日: {match.group('day')}")
        # print(f"{y_str}-{m_str}-{d_str}")
        # input()
        year_list.append(y_str)
        date_list.append(f"{y_str}-{m_str}-{d_str}")
    print(date_list,len(date_list))
    # input()
    # ヘッドラインの抽出
    pt = r'(?P<headinf>\d{3})万円/'
    change_headline = res.find_all(["div"],class_="el-date-block__heading")
    for val in change_headline:
        rate_info = str(val.find("p"))
        # print(rate_info)
        match = re.search(pt,rate_info)
        if match:
            rate_info = f"{match.group('headinf')}"
            # rate_info = f"{match.group('headinf')}万円/ｔ"
            # print(rate_info)
        head_list.append(int(rate_info))
        # input()
    print(head_list,len(head_list))
    # input()
    # # 詳細情報を抽出

    # <div class="el-accordion-item__region__inner--item"><p>変更要因<br>先週の急落から反発した銅相場は、足元のファンダメンタルズに強さは見られるも、<br>マクロ要因としてのイベントに注目が集まっている。<br>本日のFRB議長の講演を控え、市場では米金融政策の先行きに関する手掛かりを探ろうと方向感が見え難く横這いの展開。<br>一方、米長期金利の上昇に連れてドル円相場が上昇したことで国内建値は押し上げられた。<br><br>LME・為替推移<br>8/23　$9,280.50/t　→　8/26　$9,330.00/t<br>8/23　109.78円/$　→　8/26　110.15円/$</p></div>
    # pt = '<p>変更要因'
    pt = '<p>'

    change_detail = res.find_all("p")
    for val in change_detail:
        parent = val.find_parent()
        parent = "oya "+str(parent)
        # input(parent)
        if '<template #region="">' in parent:
            val = str(val)
            # print(val[:7])
            # input(val)
            if pt in val:
                val = val.replace('<p>','')
                val = val.replace('<br/>','/n')
                val = val.replace(r'</p>','')
                print(val)
                detail_list.append(val)
            
    print(detail_list,len(detail_list)) 
    # input()   
    # データーベース化
    with open("copper_data.csv","w",encoding="utf-8") as fp:
        # for date_str,head_str,detail_str in zip(date_list,head_list,detail_list):
        out_str = f"年,日付,銅ベース,変更要因\n"
        fp.write(out_str)

        for year_list,date_str,head_str,datail_str in zip(year_list,date_list,head_list,detail_list):
            out_str = f'{year_list},{date_str},{head_str},"{datail_str}"\n'
            print(out_str)
            # input()
            fp.write(out_str)

if __name__ == "__main__":
    copper_base_csv()


