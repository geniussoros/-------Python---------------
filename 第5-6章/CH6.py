import pandas as pd
import numpy as np
import schedule
import requests
import os

from datetime import datetime


def selection(latest_date):

    # 指定選股起訖日期
    date_from = "2020-01-01"
    date_to = latest_date

    # 指定候選清單
    symbol_pool = pd.read_csv("./data/utils/symbol_pool.csv", dtype=str)
    symbol_list = list(
        symbol_pool.loc[symbol_pool["industry"].isin(["電子零組件業"]), "symbolId"]
    )

    # 指定選股參數
    vol_floor = 100
    vol_length = 20
    big_vol_multiplier = 2
    k_body_ma_p = 20
    k_body_floor = 0.03
    k_body_multiplier = 2

    # 生成交易日曆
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

    # 讀取價格資料並整理起來
    path_price = {date: "./data/price/price_{}.csv".format(date) for date in open_dates}
    price_df = pd.DataFrame()
    for date in path_price.keys():
        one_day_price = pd.read_csv(path_price[date])
        one_day_price.index = [date] * len(one_day_price)
        price_df = price_df.append(
            one_day_price.loc[one_day_price["symbolId"].isin(symbol_list)]
        )
    price_df.index = pd.to_datetime(price_df.index)
    print(price_df)

    # 資料準備
    # 從 price_df 萃取出開盤價、收盤價、成交量 DataFrame
    open_df = pd.pivot_table(
        price_df, index=price_df.index, columns="symbolId", values="Open"
    )
    close_df = pd.pivot_table(
        price_df, index=price_df.index, columns="symbolId", values="Close"
    )
    vol_df = pd.pivot_table(
        price_df, index=price_df.index, columns="symbolId", values="Volume"
    )

    # 爆量長紅: Volume 大於過去均量 2 倍 + 長紅實體K > 3% + 長紅實體K > 平均K棒距離2倍

    # 判斷爆量
    vol_ma_df = vol_df.rolling(vol_length).mean()
    big_vol_filter = pd.DataFrame(
        np.where(vol_df > vol_ma_df * big_vol_multiplier, True, False),
        index=vol_df.index,
        columns=vol_df.columns,
    )

    # 長紅實體 K 距離:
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

    # 把沒量的股票篩掉
    avg_vol_df = vol_df.rolling(vol_length).mean()
    vol_floor = vol_floor * 1000
    vol_filter = pd.DataFrame(
        np.where(avg_vol_df > vol_floor, True, False),
        index=avg_vol_df.index,
        columns=avg_vol_df.columns,
    )

    final_select_df = big_vol_filter & big_rise_k_filter & vol_filter
    latest_symbol_select = final_select_df.loc[:, final_select_df.iloc[-1]].columns

    return latest_symbol_select


def say_hi():
    current_dt = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(current_dt + "\nHi")


def run():
    latest_date = datetime.now()
    latest_select = selection(latest_date)
    send_msg = "選股通知\n爆量長紅股:\n" + ",".join(latest_select)
    token = "這裡填入你的 line access token"
    send_message(token, send_msg)


def send_message(token, msg):
    headers = {
        "Authorization": "Bearer " + token,
        "Content-Type": "application/x-www-form-urlencoded",
    }

    payload = {"message": msg}
    r = requests.post(
        "https://notify-api.line.me/api/notify", headers=headers, params=payload
    )
    return r.status_code


schedule.clear()

schedule.every(15).seconds.do(say_hi)
schedule.every().day.at("08:00").do(run)

while True:
    schedule.run_pending()
