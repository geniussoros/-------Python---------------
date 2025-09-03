from datetime import datetime, timedelta

import pandas as pd

# CH3-4-01
print(datetime(2021, 10, 15, 17, 37, 0))

print(datetime.now())  # 取得現在時間
print(datetime.now().date())  # 取得現在日期
print(datetime.now().time())  # 取得現在時間

tt = datetime.today()  # 現在的時間，計到微秒
print(tt)
tn = datetime.now()
print(tn)
print(datetime.utcnow())  # UTC標準時間（台灣是+8）

# isoformat 語法印出的結果會用「T」來分隔日期和時間
print(str(tn.now()))
print(tn.isoformat())

tn = datetime.now()
print(tn)
ts = tn.timestamp()
print(ts)

print(datetime.fromtimestamp(ts))
tn = datetime.now()  # 取得現在時間
ts = tn.timestamp()  # 將現在時間轉成時間戳
tiso = tn.isoformat()  # 取得ISO時間

print(tn)
print(ts)
print(tiso)

print(datetime.fromtimestamp(ts))  # 將時間戳轉回標準的日期時間格式(datetime格式)
print(datetime.utcfromtimestamp(ts))  # 將時間戳轉回UTC+0格式
print(datetime.fromisoformat(tiso))  # 將ISO time轉回 datetime格式

add_30d = tn + timedelta(days=30)
add_3hr = tn + timedelta(hours=3)
print(add_30d)
print(add_3hr)
print(add_30d - tn)  # datetime的日期時間是可以直接加減的哦
print(add_3hr - tn)

now = datetime.now()  # current date and time
print(now)

# String
year = now.strftime("%Y")
print("year:", year)

month = now.strftime("%m")
print("month:", month)

day = now.strftime("%d")
print("day:", day)

time = now.strftime("%H:%M:%S")
print("time:", time)

date_time = now.strftime("%Y-%m-%d, %H:%M:%S")

print(datetime.strptime("2021-10-15", "%Y-%m-%d"))

dateString = "15/12/2021"
dateFormatter = "%d/%m/%Y"
print(datetime.strptime(dateString, dateFormatter))

dateString = "15/12/2020"
dateFormatter = "%d/%m/%Y"
print(datetime.strptime(dateString, dateFormatter))

dateString = "Monday, May 13, 2020 20:01:56"
dateFormatter = "%A, %B %d, %Y %H:%M:%S"
print(datetime.strptime(dateString, dateFormatter))

# timedelta
curr_date = "2021/10/15"
curr_date_temp = datetime.strptime(curr_date, "%Y/%m/%d")  # 轉換格式

new_date = curr_date
print(curr_date_temp)

td = timedelta(weeks=1, days=30, hours=2, minutes=40)
print(td)

dt1 = datetime(2021, 10, 15, 11, 18, 0)
dt2 = datetime(2021, 10, 14, 9, 11, 0)

print(dt1 - dt2)

td1 = timedelta(days=25)  # 30 days
td2 = timedelta(weeks=1)  # 1 week
print(td1 - td2)

# CSV  2330台積電.csv
import csv

with open('2330台積電.csv', newline='') as csvfile:
    rows = csv.DictReader(csvfile)

path = '2330台積電.csv'
with open(path, newline='', encoding='utf-8') as csvfile:
    # 如果檔案開啟文字是亂碼，要把「encoding='utf-8'」修改為 encoding='CP950'
    rows = csv.DictReader(csvfile)
    for row in rows:
        print(row['日期'], row['成交股數'])

# 轉成 CSV檔案
with open('testdata.csv', 'w', newline='') as csvFile:
    writer = csv.writer(csvFile)
    # 直接寫出標題
    writer.writerow(['name', 'age', 'number', 'address'])
    # 直接寫出資料
    writer.writerow(['kobe', 17, '09581123', 'america'])
    writer.writerow(['kevin', 32, '09325698', 'canada'])

# 指定分隔字元
with open('testdata123.csv', 'w', newline='') as csvFile:
    # 建立csv檔寫入器
    writer = csv.writer(csvFile, delimiter=':')
    # 直接寫出標題
    writer.writerow(['name', 'age', 'number', 'address'])
    # 直接寫出資料
    writer.writerow(['kobe', 17, '09581123', 'america'])
    writer.writerow(['kevin', 32, '09325698', 'canada'])

Table = [
    ['name', 'age', 'number', 'address'],  # 標題
    ['kobe', 17, '09581123', 'america'],  # 內文1
    ['kevin', 32, '09325698', 'canada']  # 內文2
]

with open('alldata.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerows(Table)

with open('testdatadict.csv', 'w', newline='') as csvFile:  # 開啟輸出的 CSV 檔案
    writer = csv.writer(csvFile, delimiter=';')  # 指定分隔符號
    writer.writerow(['name', 'age', 'number', 'address'])  # 寫入標題
    writer.writerow(['kobe', 17, '09581123', 'america'])  # 寫入一般資料
    writer.writerow(['kevin', 32, '09325698', 'canada'])  # 寫入一般資料
    # 寫入dict資料
    writer.writerow({'name': 'kobe', 'age': 17, 'number': '09581123'})
    writer.writerow({'name': 'kevin', 'age': 32, 'number': '09325698'})

# Pandas
import pandas as pd

# series系列
series_1 = pd.Series([4, 6, 1, 3])
print(series_1)

weight = pd.Series([64, 48, 82, 104], index=['jack', 'jimmy', 'john', 'joe'])
print(weight)
print(weight[0])
print(weight[1:3])
print(weight['joe'])

dic = {
    "date": ['2020/10/15', '2020/10/16', '2020/10/17', '2020/10/18', '2020/10/19', '2020/10/20', '2020/10/21'],
    "open": [200, 300, 400, 500, 600, 700, 800],
    "close": [150, 250, 350, 450, 550, 650, 750],
}
df = pd.DataFrame(dic)
df = pd.DataFrame(dic, index=df['date'])
print(df.head(5))
print(df.tail(5))
print(df.info())
df.describe()
print(df.index)
print(df.columns)
df.set_index("date", inplace=True)  # 表示將date資料轉移至index，下次呼叫value時，不會回傳 date，讓date成為key的概念。
print(df)

df.reset_index(inplace=True)  # 重製index，取代現在的index
print(df)

print(df.to_dict('dict'))  # 將 DataFrame 轉換為 index 為 key，內容各自對應順序為key-value的 dictionary 資料結構。

print(df.to_dict('list'))  # 將 DataFrame 轉換為 column 為 key，整欄位為 list-value的資料結構。

print(df.to_dict('index'))  # 將 DataFrame 轉換為 index為key，該 row 為 list-value的 資料結構。

print(df.values.tolist())  # 將 DataFrame 的 value 直接轉換為 list-list的資料結構。

# Dataframe
dic = {
    "date": ['2020/10/15', '2020/10/16', '2020/10/17', '2020/10/18', '2020/10/19', '2020/10/20', '2020/10/21'],
    "open": [200, 300, 400, 500, 600, 700, 800],
    "close": [150, 250, 350, 450, 550, 650, 750],
}
df = pd.DataFrame(dic)
df = pd.DataFrame(dic, index=df['date'])
df.set_index("date", inplace=True)

print(df)

# 以下方法二選一  第一種
# df["high"] = [111, 222, 333, 444, 555, 666, 777]
# print(df)

# 以下方法二選一  第二種
# df.insert(0,"high",[111, 222, 333, 444, 555, 666, 777])
# print(df)

df = df.append({'open': 158, 'close': 168}, ignore_index=True)
print(df)

df = df.append({'date': '2021/10/31', 'open': 158, 'close': 168}, ignore_index=True)
print(df)

# 回歸一下資料原始情況
dic = {
    "date": ['2020/10/15', '2020/10/16', '2020/10/17', '2020/10/18', '2020/10/19', '2020/10/20', '2020/10/21'],
    "open": [200, 300, 400, 500, 600, 700, 800],
    "close": [150, 250, 350, 450, 550, 650, 750],
}
df = pd.DataFrame(dic)
df = pd.DataFrame(dic, index=df['date'])
df.set_index("date", inplace=True)
df.loc['2021/12/31'] = [456, 4567]
df.loc['2021/11/31'] = [789, 6789]
print(df)

df.loc['2021/12/31'] = [456, 4567]
df.loc['2020/10/16'] = [789, 6789]
print(df)

drop_col = df.drop(['open'], axis=1)
drop_row = df.drop(['2020/10/17'], axis=0)
print(drop_col)
print(drop_row)

# loc指向的是index的名稱
print(df.loc["2020/10/19"])  # 選 "2020/10/19" 的資料
print(df.loc["2020/10/18", ['open']])  # 選"2020/10/18" 的open資料
print(df.loc[:, ['open']])  # 選所有的open資料

# iloc指向的是index的位置
print(df.iloc[3])  # 取出第四個 row
print(df.iloc[0:5, 0:1])  # 取出一個區塊 (row_idx=0, 1 and col_idx=0,1)
print(df.iloc[1:4, :])  # 根據row index選擇
print(df.iloc[:, 1:3])  # 根據column index選擇

new_dic = {
    "date": ['2020/10/15', '2020/10/16', '2020/10/17', '2020/10/18', '2020/10/19', '2020/10/20', '2020/10/21'],
    "open": [112, 157, 185, 112, 157, 185, 112],
    "close": [250, 250, 250, 125, 125, 125, 50],
}
df = pd.DataFrame(new_dic)
df = pd.DataFrame(new_dic, index=df['date'])
df.set_index("date", inplace=True)

print(df)

# 將open列的數據依照數值大小進行小至大的排序
sort_df = df.sort_values(['open'], ascending=True)
print(sort_df)

# 將open、close列數據依照數值大小進行大至小排列
sort_df = df.sort_values(['open', 'close'], ascending=False)
print(sort_df)

# concat merge02
data_1 = {
    "date": ['2020/10/15', '2020/10/16', '2020/10/17'],
    "open": [200, 300, 400],
    "close": [150, 250, 350],
}

data_2 = {
    "date": ['2020/10/19', '2020/10/20', '2020/10/21'],
    "open": [600, 700, 800],
    "close": [550, 650, 750],
}
formerdata = pd.DataFrame(data_1)
lastdata = pd.DataFrame(data_2)

data_3 = pd.concat([formerdata, lastdata])
print(data_3)

data_4 = pd.concat([formerdata, lastdata], ignore_index=True)
print(data_4)

# Numpy 處理 NaN
import pandas as pd
import numpy as np

df = pd.DataFrame(
    [
        [np.nan, 2, np.nan, 0],
        [3, 4, 6, 1],
        [np.nan, np.nan, np.nan, 5],
        [np.nan, 3, np.nan, 4]
    ],
    columns=list('ABCD')
)

print(df)
# 刪掉 NaN的對應的 colume、row，只留下資料完整的表格
clean = df.dropna()
print(clean)

# 以0填補
nadf = df.fillna(0)
print(nadf)

# 以-999填補
df99 = df.fillna(-999)
print(df99)

# 以該欄位所有資料的算術平均數做填補
mean_df = df.fillna(df.A.mean())
print(mean_df)

# 以該欄位所有資料的中位數做填補
med = df.fillna(df.median())
print(med)

df = pd.DataFrame(
    [
        [np.nan, 2, np.nan, 0],
        [3, 4, 6, 1],
        [np.nan, np.nan, np.nan, 5],
        [np.nan, 3, np.nan, 4]
    ],
    columns=list('ABCD')
)
nadf = df.fillna(0)

# 這時只要這樣做就可以存成 csv
nadf.to_csv('price_data.csv')

# 如果要讀哪份csv，可以用以下函式
pd.read_csv('2330台積電.csv')


# 爬蟲單元

# 爬取聚亨新聞

import requests
from bs4 import BeautifulSoup


# # 利用requests先get網頁的所有資料，並且在後面補上content輸出內容
res = requests.get('https://news.cnyes.com/news/cat/headline?exp=a').content

# 用 BeautifulSoup 套件解析，解析格式是： 'html.parser'
soup = BeautifulSoup(res, 'html.parser')

# 解析完後開始操作網頁內容，找出對應的資料
go = soup.find("div", {"class": "_2bFl theme-list"})
basic = 'https://news.cnyes.com'
# print(go)


news = []
for i in range(5):  # 只找最近五則新聞
    news.append(
        [
            go.find_all('a')[i].text,
            basic + go.find_all('a')[i]['href']
        ]
    )

# 把結果 條列式 print 出來
for n in news:
    print(n)

# POST
url = 'https://www.taifex.com.tw/cht/3/totalTableDate'
payload = {
    'queryType': 1,
    'goDay': '',
    'doQuery': 1,
    'dateaddcnt': '',
    'queryDate': "2021/10/16",
}
res_json = requests.post(url, payload)
soup = BeautifulSoup(res_json.content, 'html.parser').find_all('table')
print(soup)
