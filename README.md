# ZERO POS — GitHub Pages + Firebase（HTML 網頁正式版）

本版本已移除 Python 桌面程式及 `desktop/`，並補上可信任的 Firebase Cloud Functions API。GitHub Pages 只負責提供 HTML/JS；所有管理員授權、商品維護、錢包增值、交易及付款碼核銷都在 Cloud Functions 使用 Firebase Admin SDK 執行，不會把管理員金鑰放在瀏覽器。

## 專案內容

- `admin.html`：管理後台（總覽、收銀、商品、員工角色、會員查詢／現金增值、優惠券管理）。
- `member/index.html`：會員中心（Google 登入、個人資料、錢包、交易紀錄、優惠券、5 分鐘一次性付款碼）。
- `member/firebase-config.js`：現有 Firebase Web SDK 公開設定。
- `app-config.js`：Cloud Functions API URL。
- `functions/index.js`：可信任 API；驗證 Firebase ID token 及 custom claims。
- `functions/bootstrap-admin.js`：首次建立管理員角色的本機工具。
- `database/realtime-database.rules.json`：預設拒絕、會員只可讀寫本人基本資料、錢包及帳本唯讀。
- `firebase.json`、`.firebaserc`：Firebase CLI 部署設定。

## 部署前重要事項

1. Cloud Functions 部署需要 Firebase Blaze（按量計費）方案；請先在 Firebase Console 確認方案及帳單設定。不要因為部署失敗而開放資料庫公開讀寫。
2. Firebase Authentication 啟用 Google Provider。
3. 在 Firebase Authentication → Settings → Authorized domains，加入你的 GitHub Pages 網域，例如 `你的帳號.github.io`。
4. 確認 Realtime Database 位於專案 `zero-pos-b6257`，並備份現有資料。

## 部署 Cloud Functions 及資料庫規則

安裝 Node.js 20、Firebase CLI，然後在此專案根目錄執行：

```bash
npm install -g firebase-tools
firebase login
firebase use zero-pos-b6257
firebase deploy --only database,functions
```

`app-config.js` 已設定預期函式網址：

`https://us-central1-zero-pos-b6257.cloudfunctions.net/api`

若部署後 Firebase Console 顯示不同網址，請只修改 `app-config.js` 的 `API_BASE`。

## 首次管理員設定（必須做一次）

1. 先用你的 Google 帳戶登入一次會員頁面，讓帳戶出現在 Firebase Authentication → Users。
2. 在該使用者資料中複製 UID，並核對 Email。
3. 在本機安全地下載 Firebase Service Account JSON，存放在專案目錄以外；絕對不要上傳到 GitHub。
4. 在 `functions` 目錄安裝依賴，並在終端機設定憑證環境變數：

Windows PowerShell：

```powershell
cd functions
npm install
$env:GOOGLE_APPLICATION_CREDENTIALS="C:\安全位置\service-account.json"
node bootstrap-admin.js "Firebase使用者UID" "你的Google帳戶Email"
```

macOS / Linux：

```bash
cd functions
npm install
export GOOGLE_APPLICATION_CREDENTIALS="/安全位置/service-account.json"
node bootstrap-admin.js "Firebase使用者UID" "你的Google帳戶Email"
```

完成後登出並重新登入管理後台，讓 Firebase ID token 取得 `role=admin` custom claim。管理員可在後台授權其他已存在的 Firebase Authentication 使用者為 `staff` 或 `admin`。角色更改後，相關使用者需要登出再登入，讓新權限生效。

## GitHub Pages 部署前端

將 `admin.html`、`app-config.js`、`member/` 及其餘前端必要檔案推送到 GitHub repository 根目錄。GitHub repository → Settings → Pages → Deploy from a branch，選擇 `main` 及 `/ (root)`。

- 管理端：`https://你的帳號.github.io/你的Repository/admin.html`
- 會員端：`https://你的帳號.github.io/你的Repository/member/`

如果 repository 名稱不是根網域，以上路徑要保留 repository 名稱。

## 資料及權限設計

- `members/{uid}`：會員本人只可讀寫姓名、電話及 Email 等基本資料；Email 必須與登入 token 一致。
- `wallets/{uid}`、`ledger/{uid}`：會員只可讀取本人錢包及帳本，所有寫入只由 Admin SDK 執行。
- `products`：只有帶有 `staff` 或 `admin` custom claim 的登入帳戶可讀；前端不可直接寫入。
- `staff`、`orders`、`paymentCodes`：前端不可直接讀寫。
- 付款碼：8 位數字、5 分鐘有效、資料庫只存 SHA-256 雜湊、成功核銷後不可再次使用。
- 商品售價由伺服器重新讀取，不採信瀏覽器傳來的價格；錢包扣款、付款碼核銷、交易及帳本寫入在同一個 RTDB transaction 內處理。
- 現金增值只可由管理員執行；管理員不能停用或降級最後一位管理員。

## 已知部署限制

這個交付包已包含程式及規則，但不能代替你在 Firebase Console 啟用 Google 登入、設定計費、部署 Functions、建立第一位管理員，以及在 GitHub 啟用 Pages。這些步驟需要你的 Firebase／GitHub 帳戶權限，不能由靜態 HTML 自動完成。部署後首次管理員初始化完成，管理端才會真正解鎖。
