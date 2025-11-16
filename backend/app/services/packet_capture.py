# backend/app/services/packet_capture.py
from scapy.all import sniff, IP, TCP, UDP, Raw
import pandas as pd
import time
import threading

class PacketCapture:
    def __init__(self, interface="eth0", count=100, timeout=10):
        self.interface = interface
        self.count = count
        self.timeout = timeout
        self.packets = []
        self._stop_event = threading.Event()

    def _packet_handler(self, packet):
        if self._stop_event.is_set():
            return

        # استخراج الميزات الأساسية
        features = self._extract_features(packet)
        if features:
            self.packets.append(features)
            print(f"Captured packet: {features['Source IP']} -> {features['Destination IP']}")

    def _extract_features(self, packet):
        features = {
            'Timestamp': time.time(),
            'Length': len(packet),
            'Protocol': None,
            'Source IP': None,
            'Destination IP': None,
            'Source Port': None,
            'Destination Port': None,
            'Payload Size': 0,
        }

        if IP in packet:
            features['Source IP'] = packet[IP].src
            features['Destination IP'] = packet[IP].dst
            features['Protocol'] = packet[IP].proto

            if TCP in packet:
                features['Protocol'] = 'TCP'
                features['Source Port'] = packet[TCP].sport
                features['Destination Port'] = packet[TCP].dport
            elif UDP in packet:
                features['Protocol'] = 'UDP'
                features['Source Port'] = packet[UDP].sport
                features['Destination Port'] = packet[UDP].dport

            if Raw in packet:
                features['Payload Size'] = len(packet[Raw].load)

            return features
        return None

    def start_capture(self):
        print(f"Starting packet capture on interface {self.interface} for {self.timeout} seconds...")
        self.packets = []
        self._stop_event.clear()
        
        # استخدام thread لـ sniff لتجنب حظر main thread
        sniff_thread = threading.Thread(
            target=sniff, 
            kwargs={
                'iface': self.interface, 
                'prn': self._packet_handler, 
                'timeout': self.timeout,
                'stop_filter': lambda x: self._stop_event.is_set()
            }
        )
        sniff_thread.start()
        sniff_thread.join() # الانتظار حتى انتهاء الـ timeout

        print(f"Capture finished. Total packets: {len(self.packets)}")
        return pd.DataFrame(self.packets)

    def stop_capture(self):
        self._stop_event.set()
        print("Packet capture stopped.")

# مثال للاستخدام (للتجربة فقط، سيتم استدعاؤه من main.py)
if __name__ == "__main__":
    # قد تحتاج إلى تشغيل هذا بامتيازات الجذر (sudo)
    # cap = PacketCapture(interface="lo", count=5, timeout=5)
    # df = cap.start_capture()
    # print(df.head())
    pass