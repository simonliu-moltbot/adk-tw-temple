# 🏯 Taiwan Temple Fortune AI (台灣廟宇靈籤 AI)

**[English]**
A specialized Google ADK Agent that simulates drawing a fortune stick (Kau Chim / 靈籤) from a traditional Taiwanese temple. It uses Generative AI to interpret the poem and provide guidance, as well as recommend famous temples in Taiwan.

**[繁體中文]**
這是一個專門設計的 Google ADK Agent，模擬台灣傳統廟宇的求籤體驗。它利用生成式 AI 來解讀籤詩並提供指引，同時也能推薦台灣各地的著名廟宇。

## 🌟 Features / 功能

*   **求籤 (Draw Fortune Stick)**: Randomly selects a fortune stick with a traditional poem (e.g., Guan Yin Oracle).
    *   隨機抽取靈籤（如觀音靈籤）。
*   **解籤 (Interpret Fortune)**: Provides a personalized interpretation based on your question using AI.
    *   針對您的問題，透過 AI 進行籤詩解讀與建議。
*   **尋找廟宇 (Find Temples)**: Recommends famous temples in major Taiwanese cities.
    *   推薦台灣主要城市的著名廟宇。

## 🚀 Setup / 安裝與設定

### Prerequisites /事前準備
1.  **Google ADK SDK**: Ensure you have the ADK installed.
2.  **API Key**: You need a Google Gemini API Key.
    *   [Get API Key here](https://aistudio.google.com/app/apikey)

### Installation / 安裝

1.  Clone the repository:
    ```bash
    git clone https://github.com/simonliu-moltbot/adk-tw-temple.git
    cd adk-tw-temple
    ```

2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

3.  Set environment variable:
    ```bash
    export GOOGLE_API_KEY="your_api_key_here"
    ```

## 🛠 Usage / 使用方法

### Run locally (CLI) / 本機執行 (CLI)
```bash
python -m adk_tw_temple.main
```

### Run Web UI (ADK Dashboard) / 執行網頁介面
```bash
make dev
# or
adk web .
```
Access at `http://localhost:8000`.

### Run via Docker / Docker 執行
```bash
make build
make run
```

## 📂 Project Structure / 專案結構

*   `adk_tw_temple/`: Source code package.
    *   `agent.py`: Agent definition.
    *   `tools.py`: Fortune stick logic and data.
*   `tests/`: Unit tests.
*   `Dockerfile`: Docker configuration.
*   `Makefile`: Build commands.

---
**Note**: The fortune stick data is a sample for demonstration.
**注意**: 本程式內建的籤詩資料僅供示範參考，請以誠心為主。
