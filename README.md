# 🏪 Retail Analytics Platform - Roboflow Edition

**AI-Driven Business Intelligence Platform for Smart Retail Analytics**

---

## 📋 CONTENTS

- [Features](#features)
- [Setup Instructions](#setup-instructions)
- [Running the Application](#running-the-application)
- [Keyboard Controls](#keyboard-controls)
- [File Structure](#file-structure)
- [Troubleshooting](#troubleshooting)

---

## ✨ Features

✅ Real-time customer detection using Roboflow YOLO models
✅ Live webcam feed processing
✅ SQLite database for data storage
✅ Streamlit interactive dashboard
✅ Automatic statistics generation
✅ CSV export functionality
✅ Frame saving for dataset collection

---

## 🚀 Setup Instructions

### Step 1: Get Roboflow API Key

1. Visit https://roboflow.com
2. Sign up (free account)
3. Go to Settings → Account Settings
4. Copy your API Key

### Step 2: Update Configuration

1. Open `config.py`
2. Find this line:
   ```python
   ROBOFLOW_API_KEY = "YOUR_ROBOFLOW_API_KEY_HERE"
   ```
3. Replace with your actual API key:
   ```python
   ROBOFLOW_API_KEY = "your_actual_api_key_here"
   ```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Create Folders

```bash
mkdir -p data/images reports
```

---

## ▶️ Running the Application

### Option A: Main Real-time Detection

```bash
python main.py
```

This starts live webcam detection. You will see:
- ✅ Real-time video with detection boxes
- 📊 Customer count updates
- 🎯 Confidence scores
- 💾 Automatic database saving

### Option B: Streamlit Dashboard

```bash
streamlit run dashboard/app.py
```

This opens web browser with:
- 📈 Live analytics charts
- 📋 Detection history table
- 📊 Statistics metrics
- 📥 Export options

### Run Both Together (New Terminal Windows)

**Terminal 1:**
```bash
python main.py
```

**Terminal 2:**
```bash
streamlit run dashboard/app.py
```

---

## ⌨️ Keyboard Controls (in main.py)

| Key | Action |
|-----|--------|
| `q` | Quit application |
| `s` | Save current frame to `data/images/` |
| `r` | Print statistics (last 1 hour) |

---

## 📁 File Structure

```
retail_analytics_project/
│
├── main.py                    # Main application
├── config.py                  # Configuration settings
├── requirements.txt           # Python dependencies
├── README.md                  # This file
│
├── modules/
│   ├── __init__.py
│   ├── webcam_capture.py      # Webcam handling
│   ├── yolo_detector.py       # Roboflow integration
│   └── database.py            # SQLite operations
│
├── dashboard/
│   ├── __init__.py
│   └── app.py                 # Streamlit dashboard
│
├── data/
│   ├── retail.db              # SQLite database (auto-created)
│   └── images/                # Saved frames
│
└── reports/
    └── report.csv             # Exported data
```

---

## 🔧 Troubleshooting

### Problem: "Roboflow-ga ulanmadi" (Can't connect to Roboflow)

**Solution:**
1. Check API key in `config.py`
2. Make sure internet connection is active
3. Try again with correct API key

### Problem: "Webcam ochilmadi" (Webcam won't open)

**Solution:**
1. Check if webcam is connected
2. Try different camera ID in config.py:
   ```python
   CAMERA_ID = 0  # Try 1, 2, 3 if 0 doesn't work
   ```
3. Restart computer

### Problem: "ModuleNotFoundError" (Missing packages)

**Solution:**
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Problem: Database errors

**Solution:**
```bash
rm data/retail.db  # Delete database
python main.py      # Restart (creates new database)
```

---

## 📊 Data Collection Strategy

### Week 1-2: Gather Data
- Run `main.py` during business hours
- Collect 1000-2000 frames with customer presence
- Use keyboard 's' to save important frames

### Week 3: Prepare Dataset
- Label collected images (identify customer types)
- Use Roboflow web interface for annotations

### Week 4: Train Custom Model
- Upload labeled dataset to Roboflow
- Start training with custom retail data
- Get custom model with higher accuracy (90%+)

---

## 📈 Next Steps

1. **Improve Model Accuracy:**
   - Collect retail-specific images
   - Train custom Roboflow model
   - Deploy custom version

2. **Expand Analytics:**
   - Add customer journey tracking
   - Implement heatmaps
   - Add predictive analytics

3. **Production Deployment:**
   - Move to cloud (AWS/Azure)
   - Add multiple camera support
   - Implement real-time alerting

---

## 📞 Support

For issues:
1. Check Troubleshooting section above
2. Review config.py settings
3. Check Roboflow API key is correct
4. Review webcam permissions

---

## 📝 License & Attribution

- Roboflow: https://roboflow.com
- YOLO: Ultralytics YOLOv5
- OpenCV: Open Source
- Streamlit: https://streamlit.io

---

**Happy analyzing! 🎉**

Last updated: 2026