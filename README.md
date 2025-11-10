# 台北市天氣分析工具包 (Weather Analysis Toolkit for Taipei)

這是一個使用 Python 打造的天氣資料分析專案，旨在展示資料獲取、處理、分析與視覺化的完整流程。本專案特別針對「[中央研究院 史語所 數位文化中心](https://www.ith.sinica.edu.tw/Page/Dcc?S=2)」實習職缺所要求之 (A3) 程式撰寫、(C3) 資料分析 與 (B4) 資料視覺化技術進行實作。

## 🚀 專案特色

本專案展示了「即時預報」的能力：

1.  **未來 24 小時天氣預報** (`Rainfall probability.py`)
    * **功能：** 獲取台北市未來 24 小時的逐時溫度 (°C) 與預測降雨量 (mm)。
    * **應用：** 展示即時資料 (Real-time Data) 的爬取、處理與視覺化。



## 🛠️ 使用技術 (Technology Stack)

* **資料來源：** `meteostat` (一個強大且穩定的氣象資料 API，取代易失效的網頁爬蟲)
* **資料處理與分析：** `pandas` (用於資料結構化、篩選、分組與彙總)
* **資料視覺化：** `matplotlib` (用於繪製專業、清晰的折線圖與長條圖)
* **環境管理：** `venv` (Python 虛擬環境)

## 📊 成果展示

### 功能一：未來 24 小時天氣預報

此圖表展示了即時的溫度變化（折線圖）與降雨預測（長條圖），讓人能快速掌握未來天氣動態。

![未來 24 小時天氣預報圖](weather_forecast.png)

---
## ⚙️ 如何執行 (Installation & Usage)

### 1. 取得專案

```bash
# 建議您將此專案上傳到 GitHub，這裡就可以寫上 clone 指令
git clone [https://github.com/您的帳號/您的專案名稱.git](https://github.com/您的帳號/您的專案名稱.git)
cd 您的專案名稱