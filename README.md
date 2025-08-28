
# Stone • Paper • Scissors (Python)

Two ways to play:
1. **Desktop App (Tkinter)** — run locally or package as a Windows `.exe`.
2. **Web App (Streamlit)** — run locally or deploy online for free.

---

## 1) Run the Desktop App (Tkinter)

**Run directly:**
```bash
python tkinter_game.py
```

**Build a Windows .exe (no Python required to run):**
1. Install PyInstaller
   ```bash
   pip install pyinstaller
   ```
2. Build
   ```bash
   pyinstaller --onefile --windowed tkinter_game.py
   ```
   The executable will be created in the `dist/` folder.

---

## 2) Run the Web App (Streamlit)

**Install dependencies:**
```bash
pip install -r requirements.txt
```

**Run locally:**
```bash
streamlit run streamlit_app.py
```

---

## 3) Deploy Online (Free, Streamlit Cloud)

1. Push these files to a **GitHub** repo.
2. Go to **Streamlit Community Cloud** and deploy your repo.
3. Select `streamlit_app.py` as the entry file.
4. You’ll get a public URL to share.

---

## Files
- `tkinter_game.py` — GUI desktop game with scoreboard.
- `streamlit_app.py` — Web app with scoreboard + history.
- `requirements.txt` — Python dependencies for the web app.
- `README.md` — Instructions for running, packaging, and deploying.
