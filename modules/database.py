# modules/database.py
import sqlite3
import json
from datetime import datetime
from config import DATABASE_PATH, TABLE_NAME

class RetailDatabase:
    def __init__(self):
        self.db_path = DATABASE_PATH
        self.table_name = TABLE_NAME
        self.init_database()
    
    def init_database(self):
        """Initialize database with tables"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Create detections table
        cursor.execute(f'''
            CREATE TABLE IF NOT EXISTS {self.table_name} (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                customer_count INTEGER,
                confidence_score REAL,
                frame_data TEXT,
                location TEXT DEFAULT 'main_entrance'
            )
        ''')
        
        # Create daily summary table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS daily_summary (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date DATE UNIQUE,
                total_customers INTEGER,
                avg_confidence REAL,
                peak_hour TEXT,
                notes TEXT
            )
        ''')
        
        conn.commit()
        conn.close()
        print(f"✅ Database initialized at {self.db_path}")
    
    def save_detection(self, customer_count, confidence_score, frame_data=None):
        """Save a detection record"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute(f'''
                INSERT INTO {self.table_name} 
                (customer_count, confidence_score, frame_data)
                VALUES (?, ?, ?)
            ''', (customer_count, confidence_score, frame_data))
            
            conn.commit()
            return True
        except Exception as e:
            print(f"❌ Database error: {e}")
            return False
        finally:
            conn.close()
    
    def get_latest_detections(self, limit=100):
        """Get latest detection records"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute(f'''
            SELECT * FROM {self.table_name}
            ORDER BY timestamp DESC
            LIMIT ?
        ''', (limit,))
        
        rows = cursor.fetchall()
        conn.close()
        return rows
    
    def get_stats(self, hours=1):
        """Get statistics for last N hours"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute(f'''
            SELECT 
                COUNT(*) as total_detections,
                AVG(customer_count) as avg_customers,
                MAX(customer_count) as max_customers,
                AVG(confidence_score) as avg_confidence
            FROM {self.table_name}
            WHERE timestamp > datetime('now', '-{hours} hours')
        ''')
        
        result = cursor.fetchone()
        conn.close()
        
        return {
            'total_detections': result[0] or 0,
            'avg_customers': round(result[1] or 0, 2),
            'max_customers': result[2] or 0,
            'avg_confidence': round(result[3] or 0, 2)
        }
    
    def export_csv(self, filename='report.csv'):
        """Export data to CSV"""
        import pandas as pd
        
        conn = sqlite3.connect(self.db_path)
        df = pd.read_sql_query(f'SELECT * FROM {self.table_name}', conn)
        conn.close()
        
        filepath = f'reports/{filename}'
        df.to_csv(filepath, index=False)
        print(f"✅ Report saved: {filepath}")
        return filepath