# ZERO POS 完整修復檢查報告

日期：2026-12-25

## 原始版本確認

原始 `d.zip` 只有會員基本資料頁及一個管理介面草稿。管理端的 `API_BASE` 是空字串，沒有伺服器程式；商品、員工、會員查詢、增值、收銀及付款碼功能雖有畫面與呼叫位置，但實際上無法完成。會員端只有 Google 登入及基本資料讀寫。原始資料庫規則也沒有授權錢包、商品、交易、員工或付款碼資料路徑。

## 本次已補上的程式

- 管理端：總覽、收銀、商品新增／上下架、員工／管理員授權、會員查詢、現金增值、優惠券建立／停用。
- 會員端：Google 登入、個人資料、錢包餘額、增值／消費帳本、優惠券清單、8 位一次性付款碼（5 分鐘有效）。
- 後端：Firebase Cloud Functions HTTP API，驗證 Firebase ID token 及 `role` custom claim；所有管理權限均在伺服器端驗證。
- 交易安全：商品售價由伺服器讀取；錢包扣款、付款碼核銷、訂單及帳本寫入使用 Realtime Database transaction；付款碼只存 SHA-256 雜湊。
- 權限：管理員可授權 staff/admin；停用員工會移除角色 claim；避免停用／降級最後一位管理員。
- 規則：根目錄預設拒絕；會員只可讀寫自己的基本資料；錢包與帳本只可本人讀取，不能由前端寫入；管理資料只由 Admin SDK 存取。
- 部署：GitHub Pages 前端設定、Firebase CLI Functions／Rules 設定、首次管理員初始化工具及部署說明。
- 清理：已移除 `desktop/`、Python 程式、requirements 及 Python 快取，交付包只含 HTML/JS、JSON 規則及 Firebase Functions 後端原始碼。

## 靜態檢查結果

- `functions/index.js`：Node.js 語法檢查通過。
- `functions/bootstrap-admin.js`：Node.js 語法檢查通過。
- `admin.html` 模組腳本：JavaScript 語法檢查通過。
- `member/index.html` 模組腳本：JavaScript 語法檢查通過。
- Firebase Rules、firebase.json、functions/package.json：JSON 解析通過。
- 壓縮包結構：不含 `desktop/`、`.py`、`requirements.txt` 或 `__pycache__`。

## 必須由帳戶持有人完成的部署工作

本次無法代替帳戶持有人登入 Firebase／GitHub，因此尚未實際部署、連線或進行真實付款測試。上線前仍須：啟用 Google Authentication、將 GitHub Pages 網域加入 Authorized domains、確認 Firebase Blaze 計費方案、部署 Functions 及 Rules、使用本機 Service Account 安全地執行 bootstrap-admin.js 建立第一位管理員，最後部署 GitHub Pages。不可將 Service Account JSON 上傳至 GitHub。

## 範圍及限制

本版本依照原始程式已呈現的 POS 功能完成基本流程。付款碼為 8 位數、有效 5 分鐘；優惠券支援固定金額及百分比折扣。現金交易、會員錢包付款、現金增值、商品及員工管理均有後端路由。未包含第三方信用卡／FPS 收款閘道、庫存扣減、退款、日結報表、發票列印或多分店庫存同步，原始檔案亦未提供這些規格。
