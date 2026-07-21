# 專案架構分析報告 (Project Architecture Analysis)

## 1. 專案概述
本專案為一個基於 **Django 6.0** 的 Web 部落格應用程式（DjangoBlog）。專案提供文章發布與管理功能，搭配前台 HTML 範本與後台 SQLite 資料庫，並包含數個自動化腳本，用於協助建立虛擬環境、從 Google Drive 下載資料庫以及設定 Git 環境。

---

## 2. 專案目錄與檔案結構 (Directory Structure)

```text
DjangoBlog/
├── DjangoBlog/              # Django 專案核心設定目錄
│   ├── __init__.py
│   ├── asgi.py              # ASGI 異步服務入口
│   ├── settings.py          # Django 專案全域設定檔
│   ├── urls.py              # 核心路由設定
│   └── wsgi.py              # WSGI 同步服務入口
├── article/                 # Django App: 文章管理模組
│   ├── __init__.py
│   ├── admin.py             # Django Admin 後台註冊
│   ├── apps.py              # App 配置檔
│   ├── forms.py             # 表單定義 (文章表單等)
│   ├── migrations/          # 資料庫遷移檔目錄
│   ├── models.py            # 資料庫模型 (Article 模型)
│   ├── tests.py             # 單元測試檔
│   ├── urls.py              # 文章模組子路由
│   └── views.py             # 視圖邏輯 (文章列表、新增/編輯視圖)
├── templates/               # HTML 模板目錄
│   ├── base.html            # 基礎頁面模板
│   ├── components/          # 可複用組件模板
│   ├── demo-index.html      # 示範/展示用首頁模板
│   ├── index.html           # 應用程式首頁模板
│   └── post_form.html       # 文章發布/編輯表單頁面
├── documents/               # 專案文件目錄 (新增)
│   ├── project-arc.md       # 本專案架構分析文件
│   └── 002-bash-scripts.md  # Linux Bash 腳本轉換規劃文件
├── .venv/                   # Python 虛擬環境目錄 (本機運作)
├── db.sqlite3               # SQLite 資料庫檔案
├── manage.py                # Django 命令行管理工具
├── requirement.txt          # Python 套件依賴清單 (Django==6.0)
├── build_venv.bat           # [Windows] 虛擬環境自動建立腳本
├── config.bat               # [Windows] 自動化腳本共用參數設定檔
├── download_db.bat          # [Windows] 下載 Google Drive SQLite 資料庫腳本
└── setup_git.bat            # [Windows] Git 使用者資訊配置腳本
```

---

## 3. 技術棧與元件分析 (Tech Stack & Components)

### 3.1 後端與框架 (Backend Framework)
* **Python Framework**: Django 6.0
* **Data Storage**: SQLite (`db.sqlite3`)
* **Entry Points**: 
  * `manage.py` 用於執行 Django 開發伺服器、數據遷移與管理指令。
  * `wsgi.py` / `asgi.py` 用於生產環境部署。

### 3.2 現有 Windows 自動化腳本現況 (Windows Batch Scripts Analysis)
目前專案主要依賴 `.bat` 批次檔進行本機自動化：

1. **[config.bat](file:///c:/Users/admin/Desktop/DjangoBlog/config.bat)**:
   - 定義全域變數，包含：
     - `FILE_ID`: Google Drive 上的資料庫檔案 ID (`1l-p367Lp02-LpESoZuvOoT7uGO3-x20v`)
     - `DB_PATH`: SQLite 本機儲存路徑
     - `DOWNLOAD_URL`: 格式化後的 Google Drive 直連下載網址
     - `GIT_USER_NAME` / `GIT_USER_EMAIL`: Git 使用者資訊
2. **[build_venv.bat](file:///c:/Users/admin/Desktop/DjangoBlog/build_venv.bat)**:
   - 檢查 Python 環境是否存在。
   - 建立 `.venv` 虛擬環境。
   - 升級 `pip` 並從 `requirement.txt` 安裝專案依賴。
3. **[download_db.bat](file:///c:/Users/admin/Desktop/DjangoBlog/download_db.bat)**:
   - 載入 `config.bat` 變數。
   - 優先使用 `curl.exe` 或退回 `PowerShell (Invoke-WebRequest)` 下載 `db.sqlite3`。
4. **[setup_git.bat](file:///c:/Users/admin/Desktop/DjangoBlog/setup_git.bat)**:
   - 載入 `config.bat` 變數並設定區域 Git 使用者名稱與 Email。

---

## 4. 遠端部署 Linux 環境之需求點 (Linux Deployment Considerations)

為了順利部暑至遠端 Linux 環境（如 Ubuntu / Debian / RHEL 等），目前專案存在以下限制：
1. **Windows 批次檔 (`.bat`) 無法在 Linux 原生執行**：
   `build_venv.bat`、`config.bat`、`download_db.bat` 包含 Windows 語法（例如 `%~dp0`、`call`、`pause`、`powershell`、`where` 等），需轉換為 POSIX 兼容之 Shell 腳本 (`.sh`)。
2. **Python 虛擬環境路徑差異**：
   Linux 環境下虛擬環境執行檔位於 `.venv/bin/python` 與 `.venv/bin/pip`，而非 Windows 的 `.venv\Scripts\`。
3. **檔案下載工具差異**：
   Linux 上普遍內建 `curl` 或 `wget`，無需退回 PowerShell。
