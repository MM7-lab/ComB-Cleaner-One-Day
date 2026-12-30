# HANDOFF：《霞姐的一天》插畫升級

俾 AGY（Antigravity）同 Claude 睇嘅長期規格。每次開工先讀晒呢份。

## 1. 呢隻係咩
- 小學五年級堂上用嘅故事遊戲。學生代街道清潔工友霞姐做一日，五幕、每幕二選一。
- 主要喺課室大電視全班玩，亦要喺 iPad 同手機開到。
- 而家全部係 SVG 平面插畫。目標：換做溫暖嘅水彩繪本風格，令學生更有共鳴。

## 2. 分工
| 角色 | 做咩 |
|---|---|
| Tommy | 逐批批准、決定合唔合併 |
| AGY | 只出圖，放入 `art-raw/` |
| Claude | 規格、裁圖、放入遊戲、驗收、改 code |

## 3. 規矩
1. 喺 branch `agy-art` 做。唔好掂 `main`，唔好合併，唔好 force push。
2. AGY 只可以新增或更新 `art-raw/` 嘅圖同本檔第 7 節進度表。唔好改 `src/`、`tools/`、`refs/`、`art/`、`index.html`。
3. 每次只做一批。做完 push 就停，等 Tommy 批准先做下一批。
4. 圖入面唔好有文字、商標、水印、機構標誌、真人樣貌。招牌留空，遊戲會自己加字。
5. 狀態係「鎖住」嘅批次唔好開工，就算上一批做完都要等。Tommy 批准後，Claude 會改做「待做」。
6. 撞到限額或者出唔到，就喺進度表寫「撞限額」，push 完就停。唔好用其他圖頂替。唔好用另外收費嘅 API。
7. 呢個 repo 可能係公開。唔好放學校名、學生或者工友資料。

## 4. 統一風格（全部圖都要一致）
- 水彩加幼細深藍色手繪線，兒童繪本感覺，乾淨、溫暖、唔好太多細碎筆觸。
- 香港舊區街道。顏色跟參考圖：橙 `#FF8A1F`、深藍 `#1F3262`、珊瑚紅 `#F2937C`、薄荷綠 `#8ED1BD`、暖黃 `#F7C95C`。
- 霞姐：62 歲女工友，灰白短髮、草帽有橙色帽邊、橙色反光背心黃色條、米白長袖衫、深藍褲、藍手套。樣子和善有尊嚴，唔好畫到可憐、污糟或者滑稽。
- 光線由右上方嚟。

## 5. 檔案規格
| 項目 | 要求 |
|---|---|
| 格式 | PNG，16:9 橫向 |
| 大細 | AGY 內置工具嘅原生大細就得（實測 1344×756），唔使人工放大。有得揀 2K 就用 2K |
| 位置 | `art-raw/`，檔名要同參考圖一樣 |
| 參考圖 | `refs/` 同名檔案，一定要連圖俾模型，唔好淨係靠文字 |

**背景圖（`bg-*.png`）**：建築、檔口、樹、公園拱門、樓梯、地面線嘅位置同大細要同參考圖一樣。唔好加人、動物、車、垃圾桶、垃圾。

**夾埋圖（`people-a`、`people-b`、`objects`）**：
- 純 `#FF00FF` 平塗底，冇漸變、冇陰影、冇格線、冇字。
- 每件物品留喺自己嗰格嘅原位，大細、姿勢、方向跟參考圖。唔好掂到隔籬格。
- 物品本身唔好用洋紅或者粉紫色，否則去底會穿窿。

| 檔案 | 格 | 由左到右、由上到下 |
|---|---|---|
| people-a | 4×2 | 揮手、企定微笑、企定辛苦、抱住重垃圾袋、單手拎袋、手指受傷有膠布、用長柄鏟、抹汗 |
| people-b | 4×2 | 坐膠箱飲水、提起垃圾桶外殼、踎低清渠口、攰到坐低、婆婆揮手、店主揮手、途人企定、途人揮手 |
| objects | 4×4 | 漏湯水垃圾袋、垃圾袋、有碎玻璃嘅膠袋、碎玻璃、雪糕筒、打開咗嘅垃圾內袋、橙色街道垃圾桶、爛舊櫃、椅子、乾淨渠口、有落葉同煙頭嘅渠口、外賣杯、紙巾團、外賣盒、珊瑚色細垃圾袋、汽水罐 |

## 6. Prompt（英文俾模型用，連參考圖一齊）

### 背景通用
```
Repaint the attached reference image as a warm watercolor children's picture-book illustration with thin dark-navy hand-drawn outlines. Old Hong Kong neighbourhood street.
STRICT LAYOUT: keep every building, window grid, awning, blank shop sign, tree, park arch, staircase, railing, shutter and ground line at exactly the same position and size as the reference. Do not crop, zoom or shift the camera.
Do NOT add people, animals, vehicles, rubbish bins or litter. Leave all signs blank. No text, letters, logos or watermark.
Keep the lowest quarter (pavement) simple and light so characters can be placed there later.
Match the attached approved background bg-heat.png exactly in style: same line weight, paper texture, building colours, window style, air-conditioner boxes, laundry, trees and park arch. It is the same street seen from another spot.
Palette: orange #FF8A1F, navy #1F3262, coral #F2937C, mint #8ED1BD, warm yellow #F7C95C. Soft light from the upper right. 16:9, 2K or larger.
```
每張加一句：
| 檔案 | 加 |
|---|---|
| bg-heat | `Midday, strong hot sun, warm sky.` |
| bg-street | `Clear pleasant daytime, light blue sky. On the far right, behind the street, paint soft green hills above a calm pale harbour. Asphalt road with a yellow line along the bottom edge.` |
| bg-soup | `Early morning, low sun, soft golden light. Old stone retaining wall with a banyan tree and hanging roots, flat empty pavement on the left at the top of the stairs.` |
| bg-glass | `Mid-morning, light blue sky. Sloping pavement beside the stone stairs, with a red handrail.` |
| bg-bin | `Afternoon, warm light, street corner beside the yellow building. On the far right paint soft green hills above a calm pale harbour.` |
| bg-drain | `Late afternoon just before rain: soft light-grey clouds, slightly cooler colours, but still bright and clearly readable, NOT dark, no rain, no puddles, no drain cover. On the far right paint soft green hills above a calm pale harbour. Asphalt road with a yellow line along the bottom edge.` |

### 人物（people-a、people-b）
```
Repaint this character sheet as warm watercolor children's picture-book characters with thin dark-navy outlines, matching the style of the attached approved background.
Keep the 4 columns x 2 rows layout. Each figure stays in its own cell at the same position, size, pose and facing direction as the reference, with nothing crossing into the next cell.
The cleaner in the straw hat must be the SAME woman in every cell: 62 years old, short silver-grey hair, straw hat with an orange band, orange hi-vis vest with yellow stripes, cream long sleeves, navy trousers, blue gloves. Kind and dignified, never pitiful or comical.
Keep each facial expression from the reference (smiling or tired). Sweat drops go OUTSIDE the face outline only: never put any drop on the face or near the eyes, it reads as crying.
Background must be perfectly flat pure magenta #FF00FF. No shadows, gradient, grid lines, text or watermark. Never use magenta or pink-purple on the figures. 16:9, 2K or larger.
```

### 物件（objects）
```
Repaint this object sheet as warm watercolor children's picture-book objects with thin dark-navy outlines, matching the style of the attached approved background.
Keep the 4 columns x 4 rows layout. Each object stays centred in its own cell at the same position, size and angle as the reference, with clear space around it.
Background must be perfectly flat pure magenta #FF00FF. No shadows, gradient, grid lines, text, brand names or watermark. Never use magenta or pink-purple on the objects. 16:9, 2K or larger.
```

## 7. 分批同進度
只有 Tommy 喺對話批准咗，Claude 先會將下一批改做「待做」。

| 批 | 內容 | 狀態 | AGY 備註（用咗咩模型、解像度、有咩未搞掂） |
|---|---|---|---|
| 1 | `bg-heat.png`，定風格 | 完成（Tommy 2026-12-30 批准） | 模型：Antigravity 內置 `generate_image`（Nano Banana）；解像度：`1344×756`（16:9，工具原生輸出 JPG，已原像素轉存 PNG）；出圖次數：1 次（對照 `refs/bg-heat.png` 結構偏移 `(0,0)/1280`，無多餘物件／文字，招牌留空）；未搞掂：工具原生闊度為 1344px（無解像度參數可選 2K+），未達 ≥2048 要求，未作人工放大，待 Tommy／Claude 驗收決定 |
| 2 | `people-a.png`，定霞姐個樣 | 完成（Tommy 2026-12-30 批准） | 模型：Antigravity 內置 `generate_image`（Nano Banana）；解像度：`1344×756`（16:9 原生大細，原像素轉存 PNG，未人工放大）；出圖次數：2 次（第 1 次偏似幾何 icon 且缺漏湯水／膠布未夠清，按要求重出第 2 次加強繪本卡通感，揀第 2 版）；`process_art.py`：未測試（環境無 `numpy`；純 Pillow 模擬去底確認純洋紅底 `(254,1,254)`、8 格皆無過界、結構偏移 `(0,0)/1280`）；邊格未夠好：8 格人物統一、無多餘或缺少肢體／工具；第 6 格膠布紅十字面積偏細、第 4 格袋底湯水較貼近鞋面，建議驗收留意 |
| 3 | `people-b.png`、`objects.png` | 完成（Tommy 2026-12-30 批准） | 模型：Antigravity 內置 `generate_image`（Nano Banana）；解像度：兩張皆為原生 `1344×756`（16:9，原像素轉存 PNG，未人工放大）；出圖次數：`people-b` 2 次（第 1 版第 2 格右手凌空、第 3 格左手由背心正中生出、第 2/4 格眼角有細汗，第 2 版已全數修正並確保汗滴只放面龐外圍；婆婆衫用安全灰藍色免去底穿窿）、`objects` 1 次（16 件物件風格統一、無文字或商標）；`process_art.py`：未測試（環境無 `numpy`；純 Pillow 模擬去底確認純洋紅底、`people-b` 8 格及 `objects` 16 格皆無過界、結構偏移皆 `(0,0)/1280`）；備註：`people-b` 第 2 格垃圾桶外殼無畫深藍投入口、第 3 格踎低清渠口改以長鉗／長棍自然輔助，建議驗收留意 |
| 4 | `bg-street`、`bg-soup`、`bg-glass`、`bg-bin`、`bg-drain`（跟呢個次序出） | 完成（Tommy 2026-12-30 批准；後三張由 Tommy 用 Google AI Studio 出） | 模型：Antigravity 內置 `generate_image`（`gemini-nano-banana-3`）；解像度：已完成兩張皆原生 `1344×756`（16:9，原像素轉存 PNG）；已完成 2/5：`bg-street.png`（出 1 次，偏移 `(0,0)/1280`）、`bg-soup.png`（出 2 次，第 1 次畫面偏高，第 2 次修正至偏移 `(0,0)/1280`）；停工原因：出第 3 張 `bg-glass.png` 時撞限額（`Quota exceeded for model gemini-nano-banana-3: retry after 3h30m23s`，約香港時間 17:53 後恢復）；尚欠 3 張：`bg-glass.png`、`bg-bin.png`、`bg-drain.png` |

## 8. Claude 驗收
- [ ] 只改咗 `art-raw/` 同第 7 節
- [ ] 16:9、闊 1344 或以上（第 1 批實測：擺上 1920×1080 同 4K 都清楚）
- [ ] `python3 tools/check_art.py`：同參考圖疊埋，結構線對得準，最佳偏移喺 6/1280 以內
- [ ] 冇字、冇商標、冇多餘人物或物件
- [ ] `python3 tools/process_art.py`：冇過界、冇空格、冇洋紅邊
- [ ] `python3 tools/build.py` 後喺六個尺寸玩一次（`python3 tools/play_test.py`），字同人物睇得清楚
- [ ] 霞姐每格都係同一個人，表情啱情節
- [ ] 成個 `index.html` 細過 8 MB

### 已批准嘅風格樣板
- 背景同畫風：`art-raw/bg-heat.png`。之後每次出圖，除咗同名參考圖，都要連呢張一齊俾模型。
- 霞姐個樣：`art-raw/people-a.png`。

### 第 1 批驗收（Claude）
- 範圍啱：只改咗 `art-raw/bg-heat.png` 同進度表，`main` 冇郁。
- 對位：分 18 區同參考圖比較，全部零偏移。冇字、冇商標、冇多餘人物或物件。
- 解像度 1344×756 接受，見第 5 節。
- Claude 執咗自己嗰邊三樣：高身畫面頂部天空接口、底部幼線、細手機兩側接口；`refs/bg-soup.png` 影闊咗。
- Tommy 已批准。

### 第 2 批驗收（Claude）
- 範圍啱：只改咗 `art-raw/people-a.png` 同進度表，`main` 冇郁。
- 8 格同一個人、同一身衫，位置零偏移，冇過界，手指同工具數目啱。
- 去底後喺四種底色睇過，冇洋紅邊。六個尺寸玩晒冇出錯。
- Claude 執咗：收緊去底（清紫影、先放大再裁）；4 格眼角旁嘅細汗遠睇似眼淚，用 `tools/touchups.json` 抹走。原圖冇改。
- Tommy 已批准。

### 第 3 批驗收（Claude）
- 呢批喺狀態仲係「鎖住」時已經開工；範圍啱，只加咗兩張圖同更新進度表，所以照驗。
- people-b 8 格、objects 16 件：位置零偏移、冇過界、冇字冇商標，去底冇穿窿。汗滴全部喺面外面。婆婆件衫改做灰藍，避開洋紅，啱。
- Claude 執咗：第 2 格外殼冇投入口，由 `objects` 嘅垃圾桶抄過去貼返（`tools/touchups.json`）。原圖冇改。
- 第 3 格清渠口用長鉗，合理，接受。
- 六個尺寸玩晒冇出錯。Tommy 已批准。

### 第 4 批驗收（Claude）
- `bg-street`、`bg-soup`：範圍啱、分區零偏移、冇字冇商標、同 bg-heat 似同一條街。建議批准。
- Claude 執咗自己嗰邊：天空向上延伸改用抹勻頂色（`art/top-*.webp`），冇直紋；放工嗰幕加黃昏色。
- `bg-glass`：Tommy 用 Google AI Studio 出，2576×1449，分區零偏移，畫風同其餘一致。建議批准。
- `bg-bin`、`bg-drain`：同樣由 AI Studio 出，2576×1449，結構位置零偏移，冇字冇商標。
- 天空延伸改用中位數濾波，樓宇邊位清晰、冇直紋。
- 背景 6/6、人物同物件 32/32，成個 `index.html` 3.2 MB。六個尺寸由頭玩到尾，冇出錯。
- Tommy 已批准並合併去 `main`。

## 9. Claude 用嘅指令
```
python3 tools/process_art.py   # art-raw → art
python3 tools/build.py         # src + art → index.html
python3 tools/play_test.py     # 實玩同截圖
python3 tools/export_refs.py   # 只有改咗 src/ 畫法先要
```
改咗遊戲文字，`build.py` 會報缺字，要由 Claude 重新出字型 `src/fonts.css`。
