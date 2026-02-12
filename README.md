# SwingVol-Predictor

這是一個基於波動率的價格區間預測工具，採用雙軌制架構設計。

## 系統架構

我們不再使用龐大的 DataFactory，而是將流程拆分為兩條獨立的軌道：

- **Pipeline A (FinMind)**: 適合台股交易，資料完整，需要 API Token。
- **Pipeline B (yfinance)**: 適合美股、國際盤或快速測試，免費且不需 Token。

### 檔案結構

```text
SwingVol-Predictor/
├── configs/
│   ├── config_finmind.yaml    # FinMind 專用設定 (Token, 台股代號)
│   └── config_yfinance.yaml   # yfinance 專用設定 (美股代號)
├── src/
│   ├── finmind_pipeline/      # [軌道 A] FinMind 專用區
│   ├── yfinance_pipeline/     # [軌道 B] yfinance 專用區
│   ├── shared/                # [共用邏輯區] 純數學公式與統計模型
│   └── strategy/              # [策略區] 價格區間計算
└── main.ipynb                 # 入口：在此決定呼叫 A 或 B
```

## 使用方式

1.  根據需求在 `configs/` 下設定對應的參數。
2.  開啟 `main.ipynb`。
3.  設定 `PIPELINE` 變數為 `"FINMIND"` 或 `"YFINANCE"`。
4.  執行所有儲存格即可獲得預測結果。

## 開發規範

- 保持單一職責原則：每個檔案盡量小於 50 行。
- 共用數學邏輯應放在 `src/shared/`。
- 資料清洗後的欄位需標準化。
