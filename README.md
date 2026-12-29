# lab_hardstudy
Study materials from the institute

## 論文閱讀庫

[論文索引](01-Papers/README.md) · [文獻比較](comparison.md) · [研究靈感](ideas.md) · [Meeting 紀錄模板](Templates/meeting.md)

### 收錄第一篇

在專案根目錄用 Python 3.9 以上版本執行下列範例。把出版年、短名、標題與網址換成想讀的論文。

```bash
python3 Scripts/paper.py 2017 transformer "Attention Is All You Need" https://arxiv.org/abs/1706.03762
```

1. 開啟新建的 `01-Papers/2017/transformer/README.md`。第一次只要寫下「為什麼讀」和「一句話結論」。
2. 精讀時補上關鍵圖表與限制。更新筆記頂端的閱讀狀態後，執行 `python3 Scripts/paper.py` 重建索引。索引由程式產生，手動修改會被覆蓋。
3. 要報告時，依照 [簡報大綱](Templates/paper/slides/README.md) 備課，把簡報和講稿放進該篇的 slides 目錄。報告後把待驗證的問題移到研究靈感。
4. 將新增的目錄和索引一起提交到 Git。

也可以直接複製 [paper 模板](Templates/paper) 到 `01-Papers/出版年/短名/`，改好標題與來源後再重建索引。

### 檔案與連結

- 原文可在各篇目錄存成 `paper.pdf`，預設由 Git 忽略。分享前請確認授權，並檢查簡報內的圖表與未公開資料。
- 從出版社匯出 BibTeX，存成同目錄的 `reference.bib`。
- 未來建立 Notion 資料庫後，可用「出版年/短名」當識別碼，在筆記填入 Notion 頁面網址，在 Notion 貼回 GitHub 筆記連結。目前採手動連結。
