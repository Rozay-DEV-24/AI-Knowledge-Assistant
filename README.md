# 🎾 Videometrics MVP — Edge AI for Racket Sports

AI-powered video analytics system for **Tennis, Padel, and Pickleball**.  
Upload a fixed-camera match video, mark the court corners, and get **player movement metrics** including running distance, heatmaps, and per-frame CSV exports.

---

## ✨ Features
- **Player Tracking** — YOLO + ByteTrack for ID-consistent tracking of players.
- **Running Distance** — Real-world distance computed via homography transform.
- **Movement Heatmaps** — Court-mapped density visualization of player positions.
- **Court Calibration** — Manual corner selection ensures accurate coordinate mapping.
- **Data Export** — Download per-frame metrics (`time, x, y, cumulative distance`) as CSV.
- **Optimized Pipeline** — Frame sampling + trajectory smoothing for faster, stable inference.
- **Progress UI** — “Uploading → Processing → Rendering” states in the React frontend.

---

## 🛠 Tech Stack
- **Backend:** FastAPI, Python 3.13, OpenCV, Ultralytics YOLO, NumPy, Matplotlib  
- **Frontend:** React 19, TypeScript, Tailwind CSS, Vite  
- **Data Handling:** CSV export, homography for pixel → court mapping

---

## 🚀 Getting Started

### Prerequisites
- Python 3.13  
- Node.js v22+  

### Backend Setup
```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```
Visit: [http://localhost:5173](http://localhost:5173)

---

## 📊 Example Output
- **Running Distance:**  
  - P1: 70.8 m  
  - P2: 35.4 m  

- **Heatmap:**  
  <img src="docs/sample_heatmap.png" width="400"/>

- **CSV Metrics:**  
  | time_s | x_m   | y_m   | cum_dist_m | player |
  |--------|-------|-------|------------|--------|
  | 0.033  | 1.52  | 3.84  | 0.0        | P1     |
  | 0.066  | 1.58  | 3.90  | 0.09       | P1     |

---

## 🔮 Next Steps
- Doubles support (4 players + team clustering)  
- Ball tracking for **possession stats & error shot detection**  
- Edge deployment with low-latency inference  

---

## 📜 License
MIT License
