import pandas as pd
import requests
import time
import csv

date_range = [
    i.strftime(
        '%Y%m%d'
    ) for i in pd.date_range(
        '2015-01-01',
        '2020-12-31'
    )
]

# 因為資料是從最舊的開始抓取，所以將list倒轉
date_range.reverse()

for d in date_range:
    url = 'https://www.twse.com.tw/exchangeReport/MI_INDEX'
    formdata = {
        'response': 'csv',
        'date': d,
        'type': 'ALLBUT0999',
    }

    # 取得資料並且解析
    r = requests.get(url, params=formdata)
    r.text.encode('utf8')
    cr = csv.reader(r.text.splitlines(), delimiter=',')
    my_list = list(cr)

    # 開始做資料整理
    if len(my_list) > 0:
        for i in range(len(my_list)):
            if len(my_list[i]) > 0:
                if my_list[i][0] == '證券代號':
                    new_list = my_list[i:]
                    break
        for j in range(len(new_list)):
            if j != 0:
                try:
                    new_list[j][0] = new_list[j][0].split('"')[1]
                except:
                    break
        df = pd.DataFrame(new_list[1:], columns=new_list[0])
        # TODO 這邊請手動新增資料夾，並將檔案存在指定資料夾內，否則檔案會超多份哦
        filename = './data/price/price_{}.csv'.format(d)
        # 寫入csv
        df.to_csv(filename)
        print('Date {} file done'.format(d))
        time.sleep(3.2)
    else:
        print('Date {} no data'.format(d))


# 實戰（四）：取得每日全市場本益比與殖利率資料
def get_Yield():
    html_url = 'https://www.twse.com.tw/exchangeReport/BWIBBU_d?response=html&date=20201111&selectType=ALL'
    table = pd.read_html(html_url)
    print(table)
