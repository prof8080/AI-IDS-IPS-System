// frontend/src/components/TrafficMonitor.jsx
import React from 'react';

const TrafficMonitor = () => {
  return (
    <div>
      <h1 className="text-3xl font-bold leading-tight text-gray-900 mb-6">Real-time Traffic Monitor</h1>
      <div className="bg-white shadow overflow-hidden rounded-lg p-6">
        <p className="text-gray-600">
          This section would typically display real-time network traffic data,
          such as packets per second, protocol distribution, and a live feed of captured packets.
          <br/>
          **Implementation Note:** A WebSocket connection to the FastAPI backend (`/ws/traffic`)
          would be required here to stream live packet data for a true real-time monitor.
        </p>
        
        <div className="mt-4 p-4 bg-gray-50 border border-gray-200 rounded-md">
          <h3 className="text-lg font-semibold mb-2">Live Feed Placeholder</h3>
          <ul className="space-y-1 text-sm text-gray-700">
            <li>[10:00:01] TCP 192.168.1.10 -> 8.8.8.8 (Benign)</li>
            <li>[10:00:02] UDP 10.0.0.5 -> 192.168.1.1 (Benign)</li>
            <li>[10:00:03] **ALERT:** SYN Flood from 172.217.0.1 (High)</li>
            <li>[10:00:04] TCP 192.168.1.10 -> 8.8.8.8 (Benign)</li>
          </ul>
        </div>
      </div>
    </div>
  );
};

export default TrafficMonitor;