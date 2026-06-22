# modules/yolo_detector.py
import cv2
import os
from config import (
    CONFIDENCE_THRESHOLD,
    IMAGE_SAVE_PATH
)

class RoboflowDetector:
    def __init__(self):
        """Initialize YOLOv8 local detector (tez, lag yo'q)"""
        try:
            from ultralytics import YOLO
            
            print("🤖 YOLOv8 local model yuklanmoqda...")
            self.model = YOLO('yolov8n.pt')
            
            print("✅ YOLOv8 model loaded successfully!")
            self.initialized = True
            
        except Exception as e:
            print(f"❌ YOLOv8 error: {e}")
            self.initialized = False
    
    def predict(self, frame):
        """Frame-dan xaridorlarni aniqlash (INSTANT)"""
        if not self.initialized:
            return {
                'customer_count': 0,
                'confidence': 0,
                'detections': [],
                'error': 'Model not initialized'
            }
        
        try:
            # YOLOv8 prediction (instant, no network)
            results = self.model(frame, conf=CONFIDENCE_THRESHOLD, verbose=False)
            
            detections = []
            confidences = []
            
            for result in results:
                boxes = result.boxes
                
                for box in boxes:
                    x1, y1, x2, y2 = box.xyxy[0]
                    confidence = float(box.conf[0])
                    class_id = int(box.cls[0])
                    class_name = result.names[class_id]
                    
                    # Person-ni filter qil
                    if class_name == 'person':
                        center_x = (int(x1) + int(x2)) // 2
                        center_y = (int(y1) + int(y2)) // 2
                        width = int(x2 - x1)
                        height = int(y2 - y1)
                        
                        detections.append({
                            'x': center_x,
                            'y': center_y,
                            'width': width,
                            'height': height,
                            'confidence': confidence,
                            'class': class_name,
                            'x1': int(x1),
                            'y1': int(y1),
                            'x2': int(x2),
                            'y2': int(y2)
                        })
                        
                        confidences.append(confidence)
            
            customer_count = len(detections)
            avg_confidence = sum(confidences) / len(confidences) if confidences else 0
            
            return {
                'customer_count': customer_count,
                'confidence': round(avg_confidence, 3),
                'detections': detections,
                'error': None
            }
            
        except Exception as e:
            print(f"❌ Prediction error: {e}")
            return {
                'customer_count': 0,
                'confidence': 0,
                'detections': [],
                'error': str(e)
            }
    
    def draw_detections(self, frame, detections):
        """Frame-ga boxlarini chizish"""
        for detection in detections:
            try:
                x1 = detection.get('x1', 0)
                y1 = detection.get('y1', 0)
                x2 = detection.get('x2', 0)
                y2 = detection.get('y2', 0)
                confidence = detection.get('confidence', 0)
                class_name = detection.get('class', 'Person')
                
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                
                label = f"{class_name}: {confidence:.2f}"
                cv2.putText(frame, label, (x1, y1 - 10),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
            
            except Exception as e:
                print(f"Draw error: {e}")
                continue
        
        return frame
    
    def save_frame(self, frame, filename=None):
        """Frame-ni saqlash"""
        if not IMAGE_SAVE_PATH:
            return None
        
        os.makedirs(IMAGE_SAVE_PATH, exist_ok=True)
        
        if filename is None:
            from datetime import datetime
            filename = datetime.now().strftime("%Y%m%d_%H%M%S.jpg")
        
        filepath = os.path.join(IMAGE_SAVE_PATH, filename)
        cv2.imwrite(filepath, frame)
        
        return filepath