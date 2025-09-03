# 5-1 視覺化確保資料正確
#%%
# 匯入相關套件
import pandas as pd
import matplotlib.pyplot as plt


"""
    如果你的價量資料是從 yahoo finance 抓回來的
    那麼原則上會依各自的股票代碼分別儲存
    例如下方範例的 price_2330.csv

    但如果是從證交所拿資料回來
    為了每日更新最新的價量資料
    拿「每日收盤行情」的資料會比較容易維護
    但會是以每個日期來儲存資料
    例如 price_20211229.csv
"""

# 讀取價格csv資料
price = pd.read_csv("price_2330.csv")

# 把日期字串轉成Python讀得懂的日期格式，並放到DataFrame 的 index，使之成為 DatetimeIndex，方便plt繪圖時自動將日期帶入 X 軸

price.index = pd.to_datetime(price["Date"])

# 畫出收盤價的折線圖，並用plt.show顯示結果
plt.plot(price["close"])
plt.show()
#%%

# 5-2

## 載入套件包
import pandas as pd
import numpy as np
import os


## 定義候選股票清單

### 自定義候選股票清單
symbol_list = ["2303", "2330"]

### 從產業分類挑選候選股票清單
symbol_pool = pd.read_csv("./data/utils/symbol_pool.csv", dtype=str)
symbol_list = list(symbol_pool.loc[symbol_pool["industry"].isin(["金融保險業"]), "symbolId"])

### 全選
symbol_pool = pd.read_csv("./data/utils/symbol_pool.csv", dtype=str)
symbol_list = list(symbol_pool["symbolId"])


## 指定選股資料起訖日期
date_from = "2019-01-01"
date_to = "2020-12-31"


## 生成交易日曆
date_range = pd.date_range(date_from, date_to)
date_range_str = [date.strftime("%Y%m%d") for date in date_range]
dir_and_files = os.listdir("./data/price")
all_open_dates = [
    f.split("_")[-1].split(".")[0]
    for f in dir_and_files
    if f[:5] == "price" and f[-4:] == ".csv"
]

open_dates = [date for date in date_range_str if date in all_open_dates]
print(open_dates)


## 備用資料：讀取並整理資料格式
path_price = {date: "./data/price/price_{}.csv".format(date) for date in open_dates}
price_df = pd.DataFrame()
for date in path_price.keys():
    one_day_price = pd.read_csv(path_price[date])
    one_day_price.index = [date] * len(one_day_price)
    price_df = price_df.append(
        one_day_price.loc[one_day_price["symbolId"].isin(symbol_list)]
    )
price_df.index = pd.to_datetime(price_df.index)


# 5-3 選股一

## 指定選股起訖日期
date_from = "2020-11-01"
date_to = "2020-12-31"


## 指定候選清單
symbol_pool = pd.read_csv("./data/utils/symbol_pool.csv", dtype=str)
symbol_list = list(symbol_pool.loc[symbol_pool["industry"].isin(["金融保險業"]), "symbolId"])


## 指定殖利率參數
div_floor = 5
vol_floor = 100
vol_length = 20


## 備用資料：讀取並整理資料格式
path_pe = {date: "./data/new_pe/pe_{}.csv".format(date) for date in open_dates}
collect_pe = pd.DataFrame()
for date in path_pe.keys():
    one_day_pe = pd.read_csv(path_pe[date])
    if pd.to_datetime(date) < pd.to_datetime("20170413"):
        one_day_pe.columns = [
            "symbolId",
            "symbolName",
            "pe",
            "div",
            "pb",
        ]  # 2017/4/12以前
    else:
        one_day_pe.columns = [
            "symbolId",
            "symbolName",
            "div",
            "divYear",
            "pe",
            "pb",
            "earnYQ",
        ]  # 2017/4/12以前
    one_day_pe.index = [date] * len(one_day_pe)
    one_day_pe["symbolId"] = one_day_pe["symbolId"].astype(str)
    collect_pe = collect_pe.append(
        one_day_pe.loc[one_day_pe["symbolId"].isin(symbol_list)]
    )
collect_pe.index = pd.to_datetime(collect_pe.index)
collect_pe["pe"] = collect_pe["pe"].str.replace("-", "0").replace(",", "").astype(float)


## 計算選股邏輯

### 從 collect_pe 萃取出殖利率 DataFrame
div_df = pd.pivot_table(
    collect_pe, index=collect_pe.index, columns=collect_pe["symbolId"], values="div"
)

### 從 price_df 萃取出成交量 DataFrame
vol_df = pd.pivot_table(
    price_df, index=price_df.index, columns="symbolId", values="Volume"
)

### 挑出殖利率 > 5％ 的股票
div_pick = pd.DataFrame(
    np.where(div_df > div_floor, True, False),
    index=div_df.index,
    columns=div_df.columns,
)

### 成交量濾網：捨棄月均量太小的股票
avg_vol_df = vol_df.rolling(vol_length).mean()
vol_share_floor = vol_floor * 1000
vol_filter = pd.DataFrame(
    np.where(avg_vol_df > vol_share_floor, True, False),
    index=avg_vol_df.index,
    columns=avg_vol_df.columns,
)

### 取交集，得到最終結果
div_select = div_pick & vol_filter
latest_result = div_select.loc[:, div_select.iloc[-1]].columns


# 更改選股參數需求的話，可以像這樣調整
## 指定選股起訖日期

date_from = "2016-01-01"
date_to = "2020-12-31"

## 指定候選清單
symbol_pool = pd.read_csv("./data/utils/symbol_pool.csv", dtype=str)
symbol_list = list(symbol_pool["symbolId"])

## 指定殖利率參數
div_floor = 5


# 5-3 選股二

## 指定選股起訖日期

date_from = "2020-01-01"
date_to = "2020-12-31"

## 指定候選清單
symbol_pool = pd.read_csv("./data/utils/symbol_pool.csv", dtype=str)
symbol_list = list(
    symbol_pool.loc[symbol_pool["industry"].isin(["電子零組件業"]), "symbolId"]
)

## 指定邏輯參數
vol_ma_p = 20
big_vol_multiplier = 2
k_body_floor = 0.03
k_body_ma_p = 20
k_body_multiplier = 2
vol_floor = 100


## 計算選股邏輯

### 從 price_df 萃取出開盤價 DataFrame
open_df = pd.pivot_table(
    price_df, index=price_df.index, columns="symbolId", values="Open"
)

### 從 price_df 萃取出收盤價 DataFrame
close_df = pd.pivot_table(
    price_df, index=price_df.index, columns="symbolId", values="Close"
)

### 從 price_df 萃取出成交量 DataFrame
vol_df = pd.pivot_table(
    price_df, index=price_df.index, columns="symbolId", values="Volume"
)


### 挑出爆量的股票
vol_ma_df = vol_df.rolling(vol_ma_p).mean()
big_vol_filter = pd.DataFrame(
    np.where(vol_df > vol_ma_df * big_vol_multiplier, True, False),
    index=vol_df.index,
    columns=vol_df.columns,
)

### 挑出長紅的股票
k_body_range = (close_df - open_df) / open_df  # 正的是紅K、負的是黑K
k_body_range_ma = k_body_range.rolling(k_body_ma_p).mean()

big_rise_k_filter = pd.DataFrame(
    np.where(
        (k_body_range > k_body_floor)
        & (k_body_range > k_body_range_ma * k_body_multiplier),
        True,
        False,
    ),
    index=k_body_range.index,
    columns=k_body_range.columns,
)

### 交易量濾網：捨棄月均量太小的股票
avg_vol_df = vol_df.rolling(vol_length).mean()
vol_share_floor = vol_floor * 1000
vol_filter = pd.DataFrame(
    np.where(avg_vol_df > vol_share_floor, True, False),
    index=avg_vol_df.index,
    columns=avg_vol_df.columns,
)

### 取交集，得到最終結果
final_select = big_vol_filter & big_rise_k_filter & vol_filter
latest_result = final_select.loc[:, final_select.iloc[-1]].columns

print(latest_result)
