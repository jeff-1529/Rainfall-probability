#!/usr/bin/env python
# coding: utf-8

"""
專案名稱：台北市天氣資料獲取與視覺化 (使用 Meteostat)
作者：[請填入你的名字]
日期：2025/11/10
描述：
此腳本使用 'meteostat' 函式庫獲取台北市未來 24 小時的
每小時溫度與預測降雨量，將結果匯出為 CSV 檔案，
並產生一個視覺化圖表 (weather_forecast.png)。
"""
import pandas as pd
import time
from datetime import datetime, timedelta
from meteostat import Point, Hourly  # <-- 確保這一行存在且正確
import matplotlib.pyplot as plt # 導入視覺化函式庫

def get_taipei_weather():
    """
    使用 meteostat 獲取台北市未來 24 小時的每小時天氣預報
    """
    
    # 1. 設定時間範圍
    start_time = datetime.now()
    end_time = start_time + timedelta(days=1)

    # 2. 設定地點 (台北市政府)
    taipei_location = Point(25.0330, 121.5654)

    print(f"正在從 {start_time} 到 {end_time} 獲取台北市的天氣資料...")

    # 3. 獲取每小時資料
    try:
        data = Hourly(taipei_location, start_time, end_time)
        data = data.fetch()

        if data.empty:
            print("錯誤：無法獲取資料，Meteostat 未返回任何內容。")
            return None

        # 4. 資料清理
        final_data = data[['temp', 'prcp']]
        final_data['prcp'] = final_data['prcp'].fillna(0)
        final_data.rename(columns={
            'temp': '溫度 (°C)',
            'prcp': '預測降雨量 (mm)'
        }, inplace=True)
        
        return final_data

    except Exception as e:
        print(f"獲取資料時發生錯誤: {e}")
        return None

# ⭐ [新功能] 繪製並儲存圖表
def plot_weather_forecast(df):
    """
    使用 Matplotlib 將天氣資料繪製成圖表並儲存
    """
    print("正在產生視覺化圖表...")
    
    # 準備字體，確保能顯示中文 (Windows/Mac 通用)
    plt.rcParams['font.sans-serif'] = ['Microsoft JhengHei', 'PingFang TC', 'Arial Unicode MS', 'sans-serif']
    plt.rcParams['axes.unicode_minus'] = False # 解決負號顯示問題

    fig, ax1 = plt.subplots(figsize=(15, 7)) # 建立一個圖表，ax1 是左邊的 Y 軸

    # 1. 繪製溫度 (折線圖)
    color = 'tab:red'
    ax1.set_xlabel('時間 (小時)', fontsize=12)
    ax1.set_ylabel('溫度 (°C)', color=color, fontsize=12)
    ax1.plot(df.index, df['溫度 (°C)'], color=color, marker='o', label='溫度')
    ax1.tick_params(axis='y', labelcolor=color)
    
    # 2. 建立第二個 Y 軸 (共享 X 軸)
    ax2 = ax1.twinx()
    color = 'tab:blue'
    ax2.set_ylabel('預測降雨量 (mm)', color=color, fontsize=12)
    
    # 3. 繪製降雨量 (長條圖)
    ax2.bar(df.index, df['預測降雨量 (mm)'], color=color, alpha=0.6, width=0.03, label='降雨量')
    ax2.tick_params(axis='y', labelcolor=color)

    # 4. 設定圖表標題和格式
    plt.title('台北市未來 24 小時天氣預報', fontsize=16)
    fig.tight_layout() # 自動調整排版
    
    # 5. 設定 X 軸的時間格式
    plt.gca().xaxis.set_major_formatter(plt.FixedFormatter(df.index.strftime('%m/%d %H:%M')))

    # 6. 儲存圖檔
    output_image = "weather_forecast.png"
    plt.savefig(output_image)
    print(f"圖表已儲存至 {output_image}")


def main():
    """主執行函式"""
    print("開始獲取天氣資料...")
    
    weather_df = get_taipei_weather()

    if weather_df is not None and not weather_df.empty:
        # 儲存為 CSV
        output_filename = "台北市即時天氣_meteostat.csv"
        weather_df.to_csv(output_filename, encoding='utf-8-sig')
        print(f"資料獲取完畢！已儲存至 {output_filename}")

        # --- 新增的步驟 ---
        plot_weather_forecast(weather_df) # 呼叫繪圖函式
        # ---------------------

        print("\n========================================")
        print("資料預覽（前 5 筆）：")
        print(weather_df.head())
        print("========================================")
    else:
        print("沒有獲取到任何資料，請檢查程式或網路連線。")

if __name__ == "__main__":
    main()