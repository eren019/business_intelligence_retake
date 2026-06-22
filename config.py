# config.py
# Configuration file for Retail Analytics Platform

# ==================== YOUTUBE LIVE STREAM SETTINGS ====================
# YouTube URL (jonli video yoki vosita video)
#YOUTUBE_URL = "https://www.youtube.com/live/CmtuOVxcKRo?si=4LWVmUKI_mjCjXFm"#"https://www.youtube.com/watch?v=YOUR_YOUTUBE_URL_HERE"
YOUTUBE_URL = "https://www.youtube.com/live/7-oD0lZA7JQ?si=7pdl-teupnDzmK_O" 

# Yoki YouTube Channel URL (agar jonli translyatsiya bo'lsa)
# YOUTUBE_CHANNEL_URL = "https://www.youtube.com/@channel_name/live"
 
# ==================== STREAM SETTINGS ====================
USE_YOUTUBE = True  # YouTube dan foydalanish (True/False)
USE_WEBCAM = False  # Webcam dan foydalanish (True/False)
 
# Agar ikkalasini ham ishlatmoqchi bo'lsangiz:
# USE_YOUTUBE = True
# USE_WEBCAM = True

# ==================== ROBOFLOW SETTINGS ====================
ROBOFLOW_API_KEY = "VYnEObb1c62LYQ8fbRTR"  # O'z API key qo'ying
ROBOFLOW_PROJECT = "retail-detection-kl8g5"  # Model nomi
ROBOFLOW_VERSION = 1  # Model version

# ==================== DATABASE SETTINGS ====================
DATABASE_PATH = "data/retail.db"
TABLE_NAME = "detections"

# ==================== VIDEO SETTINGS ====================
FRAME_WIDTH = 640
FRAME_HEIGHT = 480
FPS = 30
# YouTube stream quality (highest, high, medium, low)
YOUTUBE_QUALITY = "best"

# ==================== WEBCAM SETTINGS ====================
# CAMERA_ID = 0  # Default webcam (0 = birinchi webcam)
# FRAME_WIDTH = 640
# FRAME_HEIGHT = 480
# FPS = 30

# ==================== DETECTION SETTINGS ====================
CONFIDENCE_THRESHOLD = 0.5  # 50% aniqlik
SAVE_IMAGES = True  # Rasmlarni saqlash
IMAGE_SAVE_PATH = "data/images/"

# ==================== STREAM BUFFER SETTINGS ====================
BUFFER_SIZE = 30  # Frames ni buffer qilish (lag kamayish uchun)
SKIP_FRAMES = 2  # Har 2-frame-ni process qil (speed uchun)

# ==================== DASHBOARD SETTINGS ====================
STREAMLIT_THEME = "light"
DASHBOARD_PORT = 8501

# ==================== PROCESSING SETTINGS ====================
BATCH_SIZE = 32
MAX_DETECTIONS_PER_FRAME = 100

# ==================== DEBUG SETTINGS ====================
DEBUG = True  # Verbose output
SHOW_FPS = True  # Show FPS counter