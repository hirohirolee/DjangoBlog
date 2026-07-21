# Linux Bash 腳本轉換規劃書 (002-bash-scripts.md)

## 1. 轉換目標 (Objective)
將現有專案中的 Windows Batch 腳本轉換為 Linux 相容的 Bash Shell 腳本 (`.sh`)，以利遠端 Linux 伺服器部署與自動化維運。

> [!NOTE]
> 依據需求說明，**[setup_git.bat](file:///c:/Users/admin/Desktop/DjangoBlog/setup_git.bat) 無需轉換為 Bash 腳本**，因為遠端 Linux 部署環境僅作為執行環境，不會從該環境進行 Commit 或 Push 變更至 GitHub。

### 對應檔案轉換清單
| 原 Windows 腳本 | 新 Linux Bash 腳本 | 主要功能說明 | 備註 |
| :--- | :--- | :--- | :--- |
| [config.bat](file:///c:/Users/admin/Desktop/DjangoBlog/config.bat) | `config.sh` | 定義全域變數 (Google Drive 檔案 ID、資料庫路徑等) | 排除 Git 相關設定 |
| [build_venv.bat](file:///c:/Users/admin/Desktop/DjangoBlog/build_venv.bat) | `build_venv.sh` | 建立 Linux Python 虛擬環境 (.venv) 並安裝依賴包 | 轉換為 POSIX 相容 |
| [download_db.bat](file:///c:/Users/admin/Desktop/DjangoBlog/download_db.bat) | `download_db.sh` | 透過 `curl` / `wget` 下載 Google Drive 資料庫檔 | 自動備選下載工具 |
| [setup_git.bat](file:///c:/Users/admin/Desktop/DjangoBlog/setup_git.bat) | *(不需轉換)* | 設定區域 Git 使用者名稱與 Email | 遠端無 Push 需求，故略過 |

---

## 2. 核心語法與環境差異對照 (Batch vs Bash)

| 功能需求 | Windows Batch 語法 | Linux Bash 語法 |
| :--- | :--- | :--- |
| **Shebang / 檔頭** | `@echo off` | `#!/usr/bin/env bash` |
| **取得當前腳本目錄** | `%~dp0` | `SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"` |
| **載入外部設定檔** | `call config.bat` | `source "$SCRIPT_DIR/config.sh"` |
| **變數設定與引用** | `set "VAR=value"` / `%VAR%` | `VAR="value"` / `"${VAR}"` |
| **Python 執行檔路徑** | `.venv\Scripts\python.exe` | `"${SCRIPT_DIR}/.venv/bin/python"` |
| **pip 執行檔路徑** | `.venv\Scripts\pip.exe` | `"${SCRIPT_DIR}/.venv/bin/pip"` |
| **檔與目錄檢查** | `if exist ".venv"` | `if [ -d "${SCRIPT_DIR}/.venv" ]; then` |
| **命令檢查** | `where command` | `command -v command` |
| **互動暫停** | `pause` | 移除 `pause`（適合 CI/CD 及自動化部署），或改為 `read -p` |

---

## 3. 步驟規劃 (Step-by-Step Action Plan)

### **步驟一：建立 `config.sh` 設定檔**
1. 建立 `config.sh` 檔。
2. 使用 `SCRIPT_DIR` 動態解析當前目錄路徑。
3. 導出（Export）全域環境變數：
   - `FILE_ID="1l-p367Lp02-LpESoZuvOoT7uGO3-x20v"`
   - `DB_PATH="${SCRIPT_DIR}/db.sqlite3"`
   - `DOWNLOAD_URL="https://drive.google.com/uc?export=download&id=${FILE_ID}"`

---

### **步驟二：建立 `build_venv.sh` 虛擬環境建立腳本**
1. 檢查系統是否已安裝 `python3` 及 `python3-venv` 模組。
2. 判斷 `.venv` 目錄是否存在：
   - 若不存在，執行 `python3 -m venv .venv`。
3. 升級 `pip` 核心工具：`"${SCRIPT_DIR}/.venv/bin/python" -m pip install --upgrade pip`。
4. 檢查並讀取 `requirement.txt`：
   - 執行 `"${SCRIPT_DIR}/.venv/bin/pip" install -r requirement.txt`。
5. 加上適當的錯誤處理與回傳狀態碼 (`exit 1`)。

---

### **步驟三：建立 `download_db.sh` 資料庫下載腳本**
1. 引進 `source "${SCRIPT_DIR}/config.sh"` 讀取下載網址與目標路徑。
2. 檢查 Linux 系統下載工具優先順序：
   - 首選：`curl -L "${DOWNLOAD_URL}" -o "${DB_PATH}"`
   - 備選：`wget -O "${DB_PATH}" "${DOWNLOAD_URL}"`
3. 檢查下載結果，確保 `db.sqlite3` 檔案大小大於 0 位元組。

---

### **步驟四：權限設定與測試驗證 (Permissions & Verification)**
1. 為所有 `.sh` 腳本賦予可執行權限：
   ```bash
   chmod +x config.sh build_venv.sh download_db.sh
   ```
2. 執行 Bash 語法檢查（非破壞性）：
   ```bash
   bash -n config.sh
   bash -n build_venv.sh
   bash -n download_db.sh
   ```

---

## 4. 注意事項與後續部署建議 (Notes for Remote Deployment)
1. **換行符號 (Line Endings)**: Linux 腳本必須使用 **LF** (POSIX) 換行格式。在 Windows 上建立 `.sh` 檔案時需注意勿使用 `CRLF`，否則在 Linux 上執行會出現 `\r: command not found` 錯誤。
2. **本階段限制**: 本階段僅進行架構分析與 Bash 腳本規劃，**尚未修改主要專案程式碼**。當確認規劃內容無誤後，即可進行下一階段腳本編寫與驗證。

