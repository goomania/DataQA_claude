# Data Q&A — Ask Questions About Your Data with Gemini

A single-file web app that lets you upload a CSV (or use the included sample) and ask questions about it in plain English. Gemini answers with insights, numbers, and tables. Includes an auto-generated dashboard with 4 charts, stat cards, and an analysis export.

## What's in this folder

| File | Purpose |
|---|---|
| `index.html` | **The entire app.** Single file, no build step. |
| `sample_sales_data.csv` | 1,000-row synthetic retail sales dataset for testing |
| `generate_dataset.py` | Script that produced the sample (regenerate or tweak freely) |

## Deploy in 60 seconds

Pick whichever you prefer. The app is purely static — your API key lives in your browser only.

### Option 1: Netlify Drop (easiest)
1. Go to <https://app.netlify.com/drop>
2. Drag the folder (containing `index.html` and `sample_sales_data.csv`) into the dropzone
3. Open the URL Netlify gives you

### Option 2: Vercel
```bash
npm i -g vercel
cd <this-folder>
vercel
```

### Option 3: GitHub Pages
1. Push the folder to a GitHub repo
2. Settings → Pages → Deploy from branch → `main` / root
3. Visit `https://<user>.github.io/<repo>/`

### Option 4: Local only
```bash
cd <this-folder>
python3 -m http.server 8080
# Then open http://localhost:8080
```

Opening `index.html` directly in a browser also works — there's a built-in 60-row fallback that kicks in when `fetch()` is blocked by `file://`.

## First-run checklist

1. **Get a free Gemini API key** at <https://aistudio.google.com/apikey> (takes ~30 seconds)
2. Open the deployed app
3. Click **⚙️ Settings** → paste your key → check "Remember API key in this browser" if you want → **Save**
4. Click **📥 Load Sample Dataset** (or drop your own CSV)
5. You'll see:
   - A 10-row preview of your data with detected column types
   - 4 summary stat cards
   - 4 charts with dropdown selectors to change the dimension/measure
   - A Q&A panel with suggested starter questions
6. Try a question like: *"Which region has the highest profit margin?"* or *"What's the monthly revenue trend?"*
7. Click **📤 Export Analysis** to download the Q&A session as Markdown

## Test questions to try with the sample data

- What are the top 5 products by revenue?
- Compare customer segments by average order value.
- Which region has the highest return rate?
- Show me the monthly revenue trend across 2023 and 2024.
- Is there a correlation between discount rate and customer satisfaction?
- Which sales rep has the best performance?
- What's the profit margin by category?
- Are Electronics returned more often than other categories?

## Models

The Settings modal lets you pick between:
- `gemini-2.0-flash` (default, generous free tier)
- `gemini-2.5-flash`
- `gemini-1.5-flash` (fallback)

Free tier limits are roughly 15 RPM / 1500 requests per day on Flash models — plenty for exploratory analysis. If you hit a rate limit, the app shows a clear message; just wait a minute.

## How it works (so you know what to trust)

- **Everything runs in your browser.** No server, no backend.
- **Your API key** is stored in memory by default, or in `localStorage` if you tick the "Remember" box. It's sent only to `generativelanguage.googleapis.com`.
- **Your data** is sent to Gemini **as a context summary**: schema, numeric aggregates (sum/avg/min/max), top values per category, and 10 sample rows — not all 1000 rows. This keeps requests small and fast.
- Charts are computed client-side by Chart.js; Gemini doesn't draw them.

## Troubleshooting

| Symptom | Fix |
|---|---|
| "No API Key" badge stays red | Click ⚙️ Settings and paste a key |
| Charts are blank | Check that CDN scripts (Chart.js, PapaParse) loaded — if your network blocks `cdn.jsdelivr.net`, download the two JS files and swap the `<script src>` URLs to local paths |
| "API key not valid" | Double-check the key in Settings; generate a new one at aistudio.google.com/apikey |
| "Rate limit exceeded" | Wait a minute and retry |
| Empty response | The model sometimes refuses certain prompts — rephrase the question |

## Regenerating / modifying the sample

```bash
python3 generate_dataset.py   # writes sample_sales_data.csv
```

Open the script to tweak row count, product catalog, seasonality, regions, etc.

## Customizing for your own data

Drop any CSV file onto the upload zone. The app will:
1. Auto-detect column types (number / date / string)
2. Populate chart selectors with every sensible dim × measure combination
3. Build a schema-aware prompt for Gemini that references your actual column names

No configuration required.
