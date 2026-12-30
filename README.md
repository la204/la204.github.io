# LA204 能源與功能材料實驗室網站

網址：https://la204.github.io （中文）／ https://la204.github.io/en/ （English）

## 內容放在哪裡

網站文字幾乎都在 `_data/` 資料夾，每個檔案對應一頁，裡面每筆資料都有 `zh`（中文）和 `en`（英文）兩欄：

| 檔案 | 頁面 |
|---|---|
| `_data/pi.yml` | 指導教授：經歷、獲獎、研究領域 |
| `_data/research.yml` | 研究成果亮點 |
| `_data/publications.yml` | 論文平台連結 |
| `_data/facilities.yml` | 研究設施 |
| `_data/members.yml` | 實驗室成員 |
| `_data/alumni.yml` | 畢業校友 |
| `_data/events.yml` | 研討會與活動（首頁「最新消息」顯示前 3 則） |
| `_data/gallery.yml` | 活動相簿 |
| `_data/i18n.yml` | 選單與標題等固定文字 |

照片放在 `assets/img/`。

整站配色集中在 `assets/css/style.css` 最上面的 `:root`；首頁插圖是 `assets/img/hero.svg`；研究領域色塊的圖示由 `_data/pi.yml` 的 `icon` 決定。首頁會自動顯示最新 3 篇研究成果和最新 1 張相簿照片。

## 常見更新

- **新成員**：在 `members.yml` 對應組別下新增一筆。
- **學生畢業**：從 `members.yml` 刪除，加到 `alumni.yml` 對應年份。
- **新活動／研討會**：在 `events.yml` 最上面新增一筆。
- **新照片**：在 `gallery.yml` 最上面新增一筆，照片放進 `assets/img/gallery/`。
- **新設備**：在 `facilities.yml` 對應分類下新增一筆，照片放進 `assets/img/facilities/`。

存檔推送後，GitHub Pages 約 1 分鐘內自動更新網站。
