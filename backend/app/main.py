# backend/app/main.py
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pandas as pd
import json
import threading
import time

from backend.app.services.packet_capture import PacketCapture
from backend.app.services.detection_engine import DetectionEngine
from backend.app.services.alert_system import AlertSystem
from backend.app.services.threat_db import ThreatDatabase
from backend.app.models.schemas import Packet, Alert

# تهيئة الخدمات
# يجب أن يتم تهيئة هذه الخدمات مرة واحدة
try:
    detection_engine = DetectionEngine()
    # يجب أن يتم تدريب النموذج مرة واحدة قبل التشغيل
    # detection_engine.train_model() 
except Exception as e:
    print(f"Error initializing DetectionEngine: {e}")
    # يمكن أن يحدث هذا إذا لم يتم تدريب النموذج بعد
    pass 

alert_system = AlertSystem()
threat_db = ThreatDatabase()
packet_capture = PacketCapture(interface="eth0", timeout=5) # تغيير الواجهة حسب الحاجة

app = FastAPI(
    title="AI IDS/IPS System API",
    description="API for real-time network traffic analysis and threat detection.",
    version="1.0.0",
)

# إعداد CORS للسماح للواجهة الأمامية بالوصول
origins = [
    "http://localhost",
    "http://localhost:3000", # منفذ React الافتراضي
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Welcome to the AI IDS/IPS System API"}

@app.post("/api/v1/capture")
def start_capture_endpoint(capture_time: int = 5):
    """بدء التقاط الحزم لمدة محددة"""
    packet_capture.timeout = capture_time
    
    # تشغيل الالتقاط في thread منفصل لتجنب حظر API
    def capture_and_process():
        df = packet_capture.start_capture()
        if not df.empty:
            # تحويل DataFrame إلى قائمة من القواميس
            packets_list = df.to_dict('records')
            
            # التنبؤ
            try:
                predictions = detection_engine.predict(df)
            except ValueError as e:
                print(f"Prediction error: {e}")
                predictions = ["Unknown"] * len(df)
            
            # معالجة التنبؤات
            for packet_data, prediction in zip(packets_list, predictions):
                if prediction != "Benign": # افتراض أن "Benign" هو حركة المرور العادية
                    alert_data = Alert(
                        timestamp=packet_data['Timestamp'],
                        source_ip=packet_data['Source IP'],
                        destination_ip=packet_data['Destination IP'],
                        threat_type=prediction,
                        severity="High" if prediction in ["DoS", "Brute Force"] else "Medium",
                        details=json.dumps(packet_data)
                    )
                    threat_db.save_alert(alert_data)
                    alert_system.send_alert(alert_data)
            
            print(f"Processed {len(df)} packets.")
        else:
            print("No packets captured.")

    threading.Thread(target=capture_and_process).start()
    
    return {"message": f"Packet capture started for {capture_time} seconds. Processing in background."}

@app.get("/api/v1/alerts")
def get_alerts():
    """جلب آخر التنبيهات"""
    alerts = threat_db.get_alerts()
    return alerts

@app.get("/api/v1/stats")
def get_stats():
    """جلب إحصائيات النظام"""
    stats = threat_db.get_stats()
    return stats

# تشغيل الخادم (للتجربة المحلية)
# if __name__ == "__main__":
#     import uvicorn
#     uvicorn.run(app, host="0.0.0.0", port=8000)