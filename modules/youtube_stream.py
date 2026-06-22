# youtube_stream.py
import cv2
import subprocess
import os
from config import YOUTUBE_URL, YOUTUBE_QUALITY, DEBUG

class YouTubeStream:
    def __init__(self, url=None):
        """Initialize YouTube stream"""
        self.url = url or YOUTUBE_URL
        self.cap = None
        self.initialized = False
        self.frame_count = 0
        
        if DEBUG:
            print(f"🎥 YouTube stream initializing...")
            print(f"   URL: {self.url}")
        
        self._init_stream()
    
    def _init_stream(self):
        """Initialize YouTube stream using yt-dlp"""
        try:
            print("⏳ YouTube stream URL ni parse qilmoqda...")
            
            # yt-dlp orqali best quality stream URL ni olish
            cmd = [
                'yt-dlp',
                '-f', 'best',
                '-g',  # URL-ni chiqarish
                self.url
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
            
            if result.returncode != 0:
                print(f"❌ Stream URL error: {result.stderr}")
                return
            
            stream_url = result.stdout.strip().split('\n')[0]
            
            if DEBUG:
                print(f"✅ Stream URL olindi: {stream_url[:50]}...")
            
            # OpenCV bilan stream ochish
            self.cap = cv2.VideoCapture(stream_url)
            
            # Ulanish tekshirilishi
            if not self.cap.isOpened():
                print("❌ Stream ochilmadi")
                return
            
            print("✅ YouTube stream ready!")
            self.initialized = True
            
        except subprocess.TimeoutExpired:
            print("❌ Timeout: YouTube-ga ulanish vaqti o'tdi")
        except FileNotFoundError:
            print("❌ yt-dlp o'rnatilmagan. Qo'ying: pip install yt-dlp")
        except Exception as e:
            print(f"❌ Stream init error: {e}")
    
    def read_frame(self):
        """YouTube stream-dan frame o'qish"""
        if not self.initialized or self.cap is None:
            return None
        
        try:
            ret, frame = self.cap.read()
            
            if not ret:
                print("⚠️  Frame read error yoki stream tugadi")
                return None
            
            self.frame_count += 1
            
            # Frame resize (performance uchun)
            frame = cv2.resize(frame, (640, 480))
            
            return frame
            
        except Exception as e:
            print(f"❌ Read error: {e}")
            return None
    
    def release(self):
        """Stream-ni yopish"""
        if self.cap:
            self.cap.release()
            print("✅ YouTube stream closed")
    
    def get_frame_count(self):
        """Jami frames sonini olish"""
        return self.frame_count
    
    def __del__(self):
        """Destructor"""
        self.release()


class DualStream:
    """YouTube yoki Webcam-dan foydalanish"""
    
    def __init__(self, use_youtube=True, use_webcam=False):
        self.use_youtube = use_youtube
        self.use_webcam = use_webcam
        self.youtube_stream = None
        self.webcam_stream = None
        self.initialized = False
        
        if use_youtube:
            self.youtube_stream = YouTubeStream()
            if not self.youtube_stream.initialized:
                print("⚠️  YouTube stream failed, webcam-ga o'tmoqda...")
                self.use_youtube = False
                self.use_webcam = True
        
        if use_webcam:
            self.webcam_stream = WebcamCapture()
            if not self.webcam_stream.initialized:
                print("❌ Webcam ham failed")
                return
        
        self.initialized = (self.youtube_stream and self.youtube_stream.initialized) or \
                          (self.webcam_stream and self.webcam_stream.initialized)
        
        if self.initialized:
            source = "YouTube" if self.use_youtube else "Webcam"
            print(f"✅ Dual stream ready (Source: {source})")
    
    def read_frame(self):
        """Frame o'qish (YouTube yoki Webcam dan)"""
        if self.use_youtube and self.youtube_stream:
            frame = self.youtube_stream.read_frame()
            if frame is not None:
                return frame
            # YouTube failed, switch to webcam
            print("⚠️  YouTube failed, webcam-ga o'tmoqda...")
            self.use_youtube = False
            self.use_webcam = True
        
        if self.use_webcam and self.webcam_stream:
            return self.webcam_stream.read_frame()
        
        return None
    
    def release(self):
        """Barcha streamlarni yopish"""
        if self.youtube_stream:
            self.youtube_stream.release()
        if self.webcam_stream:
            self.webcam_stream.release()


# Webcam support uchun (birlashgan)
class WebcamCapture:
    def __init__(self, camera_id=0):
        """Webcam initialization"""
        self.cap = cv2.VideoCapture(camera_id)
        
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        self.cap.set(cv2.CAP_PROP_FPS, 30)
        
        if not self.cap.isOpened():
            print("❌ Webcam ochilmadi")
            self.initialized = False
        else:
            print("✅ Webcam ready")
            self.initialized = True
    
    def read_frame(self):
        """Webcam-dan frame o'qish"""
        if not self.initialized:
            return None
        
        ret, frame = self.cap.read()
        return frame if ret else None
    
    def release(self):
        """Webcam-ni yopish"""
        if self.cap.isOpened():
            self.cap.release()
            print("✅ Webcam closed")
    
    def __del__(self):
        self.release()