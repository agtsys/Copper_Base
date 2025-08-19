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

    # # 詳細情報を抽出
    pt = '<p>変更要因'

    change_detail = res.find_all('p')
    for val in change_detail:
        val = str(val)
        # print(val[:7])
        # input()
        if pt in val:
            val = val.replace('<p>','')
            val = val.replace('<br/>','/n')
            val = val.replace(r'</p>','')
            print(val)
            detail_list.append(val)
        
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


