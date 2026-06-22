# main.py
import cv2
import sys
from datetime import datetime
from config import (
    ROBOFLOW_API_KEY, USE_YOUTUBE, USE_WEBCAM, 
    YOUTUBE_URL, SKIP_FRAMES, DEBUG
)

# Import modules (updated paths)
sys.path.insert(0, '.')

try:
    from modules.yolo_detector import RoboflowDetector
    from modules.database import RetailDatabase
    from modules.youtube_stream import YouTubeStream, WebcamCapture, DualStream
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("Make sure all modules are in correct folders")
    sys.exit(1)

def main():
    """Main application loop - YouTube Live Stream Edition"""
    
    print("=" * 70)
    print("🏪 RETAIL ANALYTICS PLATFORM - YOUTUBE LIVE STREAM EDITION")
    print("=" * 70)
    
    # ============ CHECK API KEY ============
    if ROBOFLOW_API_KEY == "YOUR_ROBOFLOW_API_KEY_HERE":
        print("\n❌ ERROR: API key-ni o'zingizning keyingiz bilan almashtiring!")
        print("   📝 youtube_config.py-ni oching va ROBOFLOW_API_KEY o'zingizning keyingiz bilan almashtiring")
        return
    
    # ============ INITIALIZE COMPONENTS ============
    print("\n📍 Initializing components...")
    
    # 1. Initialize Stream (YouTube yoki Webcam)
    print(f"\n1. Stream yuklanmoqda...")
    print(f"   YouTube: {USE_YOUTUBE}")
    print(f"   Webcam: {USE_WEBCAM}")
    
    if USE_YOUTUBE and USE_WEBCAM:
        stream = DualStream(use_youtube=True, use_webcam=True)
    elif USE_YOUTUBE:
        stream = YouTubeStream(YOUTUBE_URL)
    else:
        stream = WebcamCapture()
    
    if not stream.initialized:
        print("❌ Stream initialization failed!")
        return
    
    # 2. Initialize Roboflow
    print("\n2. Roboflow Model yuklanmoqda...")
    detector = RoboflowDetector()
    
    if not detector.initialized:
        print("❌ Roboflow initialization failed!")
        return
    
    # 3. Initialize Database
    print("\n3. Database yuklanmoqda...")
    db = RetailDatabase()
    
    print("\n" + "=" * 70)
    print("✅ ALL SYSTEMS READY!")
    print("=" * 70)
    print("\n📊 Real-time detection starting...")
    print("Press 'q' to quit, 's' to save frame, 'r' for stats")
    print("-" * 70)
    
    frame_count = 0
    total_customers = 0
    detection_count = 0
    
    # ============ MAIN LOOP ============
    try:
        while True:
            # Read frame
            frame = stream.read_frame()
            if frame is None:
                print("❌ Frame read failed!")
                break
            
            frame_count += 1
            
            # Skip frames for performance
            if frame_count % SKIP_FRAMES != 0:
                continue
            
            # Detect customers
            results = detector.predict(frame)
            customer_count = results['customer_count']
            confidence = results['confidence']
            detections = results['detections']
            
            total_customers += customer_count
            detection_count += 1
            
            # Draw detections
            frame_with_boxes = detector.draw_detections(frame.copy(), detections)
            
            # Add stats to frame
            cv2.putText(frame_with_boxes, 
                       f"Customers: {customer_count}", 
                       (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            cv2.putText(frame_with_boxes,
                       f"Confidence: {confidence:.2f}",
                       (10, 70),
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            # Source indicator
            source_text = "YouTube" if USE_YOUTUBE else "Webcam"
            cv2.putText(frame_with_boxes,
                       f"Source: {source_text}",
                       (10, 110),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (100, 100, 100), 1)
            
            cv2.putText(frame_with_boxes,
                       f"Frame: {frame_count}",
                       (10, 150),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (100, 100, 100), 1)
            
            # Save to database
            db.save_detection(customer_count, confidence)
            
            # Display frame
            cv2.imshow("Retail Analytics - YouTube Edition (Press 'q' to quit)", frame_with_boxes)
            
            # Print stats every 30 detections
            if detection_count % 30 == 0:
                avg_customers = total_customers / detection_count
                print(f"[{datetime.now().strftime('%H:%M:%S')}] "
                      f"Frames: {frame_count} | "
                      f"Detections: {detection_count} | "
                      f"Current: {customer_count} | "
                      f"Avg: {avg_customers:.1f} | "
                      f"Confidence: {confidence:.2f}")
            
            # Keyboard controls
            key = cv2.waitKey(1) & 0xFF
            
            if key == ord('q'):  # Quit
                print("\n👋 Quitting...")
                break
            
            elif key == ord('s'):  # Save frame
                filepath = detector.save_frame(frame)
                print(f"✅ Frame saved: {filepath}")
            
            elif key == ord('r'):  # Get stats
                stats = db.get_stats(hours=1)
                print("\n📊 STATISTICS (Last 1 hour):")
                print(f"   Total detections: {stats['total_detections']}")
                print(f"   Avg customers: {stats['avg_customers']}")
                print(f"   Max customers: {stats['max_customers']}")
                print(f"   Avg confidence: {stats['avg_confidence']}")
                print()
    
    except KeyboardInterrupt:
        print("\n\n⚠️  Interrupted by user")
    
    except Exception as e:
        print(f"\n❌ Error: {e}")
        if DEBUG:
            import traceback
            traceback.print_exc()
    
    finally:
        # ============ CLEANUP ============
        print("\n🧹 Cleaning up...")
        
        cv2.destroyAllWindows()
        stream.release()
        
        # Final stats
        if detection_count > 0:
            print("\n📊 SESSION SUMMARY:")
            print(f"   Total frames processed: {frame_count}")
            print(f"   Total detections: {detection_count}")
            print(f"   Total customers: {total_customers}")
            print(f"   Avg per detection: {total_customers/detection_count:.2f}")
            
            stats = db.get_stats(hours=24)
            print(f"\n📈 OVERALL STATS (24 hours):")
            print(f"   Total detections: {stats['total_detections']}")
            print(f"   Avg customers: {stats['avg_customers']}")
            print(f"   Max customers: {stats['max_customers']}")
        
        print("\n✅ Application closed successfully")

if __name__ == "__main__":
    main()