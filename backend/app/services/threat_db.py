# backend/app/services/threat_db.py
from backend.app.models.schemas import Alert
from typing import List, Dict
from collections import defaultdict
import time

# قاعدة بيانات بسيطة في الذاكرة لغرض المثال
class ThreatDatabase:
    def __init__(self):
        self.alerts: List[Alert] = []
        print("Threat Database (In-Memory) Initialized.")

    def save_alert(self, alert: Alert):
        """حفظ تنبيه جديد في قاعدة البيانات"""
        self.alerts.append(alert)
        print(f"Alert saved to DB: {alert.threat_type} from {alert.source_ip}")

    def get_alerts(self, limit: int = 100) -> List[Dict]:
        """جلب آخر التنبيهات"""
        # تحويل كائنات Pydantic إلى قواميس
        return [alert.model_dump() for alert in self.alerts[-limit:][::-1]]

    def get_stats(self) -> Dict:
        """جلب إحصائيات ملخصة"""
        stats = defaultdict(int)
        for alert in self.alerts:
            stats['total_alerts'] += 1
            stats[f"threat_type_{alert.threat_type.lower().replace(' ', '_')}"] += 1
            stats[f"severity_{alert.severity.lower()}"] += 1
        
        # إحصائيات الوقت
        if self.alerts:
            stats['first_alert_time'] = self.alerts[0].timestamp
            stats['last_alert_time'] = self.alerts[-1].timestamp
            
        return dict(stats)