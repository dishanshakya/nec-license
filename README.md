# NEC AEiE License Exam Practice

A free, fast, Vercel-ready web app for practicing the **Nepal Engineering Council (NEC) Registration Examination** for **Electronics, Communication and Information Engineering (Code: AEiE)**.

## Features
- **1,000 Unique Questions (10 Sets × 100 Questions)**: Randomly mixed 1–100 per set with no chapter headings, covering all 10 AEiE syllabus chapters, NEC Act 2055 (First Amendment, 2079), and verified past exam questions.
- **Timed Mock Exam Mode**: Official NEC exam format (100 marks, 2-hour countdown timer, 50% pass mark, no negative marking, question navigator, flag for review, full post-exam review).
- **Practice Mode**: Instant feedback with simple-English explanations, bookmarking, and automatic wrong-question tracking.
- **Smart Review Tools**:
  - **Random 100-Q Mix** across all sets
  - **Wrong Questions Bank** (auto-clears once answered correctly)
  - **Bookmarks**
- **Add New Sets Without Rebuilding**: Click **Add Set** in the top bar to upload a `.json` file, paste JSON directly, or fetch a raw JSON URL — saved directly in your browser (`localStorage`). Includes a built-in **Copy AI Prompt** and **Download JSON Template** button.
- **100% Free & Local Progress**: All scores, bookmarks, and unfinished sessions are stored in `localStorage`.

## Run Locally
```bash
npm install
npm run dev
```
Open `http://localhost:5173` in your browser.

## Deploy Free on Vercel
1. Push this folder to a GitHub repository (`.pdf` files are already ignored in `.gitignore`).
2. Go to [vercel.com](https://vercel.com), click **Add New Project**, and import your repo.
3. Click **Deploy** (Vite + `vercel.json` are already configured).

## Adding Permanent Sets (Optional)
Besides importing sets in the browser UI without rebuilding, you can also place new JSON files in `public/sets/` (e.g. `set-11.json`) and add an entry to `public/sets/index.json`.
# nec-license
