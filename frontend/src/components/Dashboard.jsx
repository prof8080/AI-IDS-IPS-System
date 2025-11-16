// frontend/src/components/Dashboard.jsx
import React, { useState, useEffect } from 'react';
import axios from 'axios';

const API_URL = 'http://localhost:8000/api/v1';

const StatCard = ({ title, value, color }) => (
  <div className={`bg-white overflow-hidden shadow rounded-lg border-l-4 ${color}`}>
    <div className="px-4 py-5 sm:p-6">
      <dl>
        <dt className="text-sm font-medium text-gray-500 truncate">{title}</dt>
        <dd className="mt-1 text-3xl font-semibold text-gray-900">{value}</dd>
      </dl>
    </div>
  </div>
);

const Dashboard = () => {
  const [stats, setStats] = useState({});
  const [loading, setLoading] = useState(true);
  const [captureStatus, setCaptureStatus] = useState('');

  const fetchStats = async () => {
    try {
      const response = await axios.get(`${API_URL}/stats`);
      setStats(response.data);
    } catch (error) {
      console.error("Error fetching stats:", error);
    } finally {
      setLoading(false);
    }
  };

  const startCapture = async () => {
    setCaptureStatus('Starting capture...');
    try {
      const response = await axios.post(`${API_URL}/capture`, null, { params: { capture_time: 10 } });
      setCaptureStatus(response.data.message);
      // تحديث الإحصائيات بعد انتهاء الالتقاط (بعد 10 ثواني + وقت المعالجة)
      setTimeout(fetchStats, 12000); 
    } catch (error) {
      setCaptureStatus('Error starting capture.');
      console.error("Error starting capture:", error);
    }
  };

  useEffect(() => {
    fetchStats();
    const interval = setInterval(fetchStats, 5000); // تحديث كل 5 ثواني
    return () => clearInterval(interval);
  }, []);

  if (loading) return <div className="text-center">Loading...</div>;

  return (
    <div>
      <h1 className="text-3xl font-bold leading-tight text-gray-900 mb-6">System Dashboard</h1>
      
      <div className="mb-6">
        <button 
          onClick={startCapture} 
          className="px-4 py-2 bg-green-600 text-white font-semibold rounded-md shadow-md hover:bg-green-700 transition duration-150"
        >
          Start Packet Capture (10s)
        </button>
        <p className="mt-2 text-sm text-gray-600">{captureStatus}</p>
      </div>

      <div className="grid grid-cols-1 gap-5 sm:grid-cols-3">
        <StatCard title="Total Alerts" value={stats.total_alerts || 0} color="border-red-500" />
        <StatCard title="High Severity" value={stats.severity_high || 0} color="border-yellow-500" />
        <StatCard title="Medium Severity" value={stats.severity_medium || 0} color="border-orange-500" />
      </div>

      <div className="mt-8">
        <h2 className="text-2xl font-semibold text-gray-900 mb-4">Threat Type Distribution</h2>
        <div className="bg-white shadow overflow-hidden rounded-lg p-6">
          {Object.keys(stats).filter(key => key.startsWith('threat_type_')).map(key => (
            <div key={key} className="flex justify-between py-2 border-b last:border-b-0">
              <span className="text-gray-600 capitalize">{key.replace('threat_type_', '').replace('_', ' ')}</span>
              <span className="font-semibold text-gray-900">{stats[key]}</span>
            </div>
          ))}
          {Object.keys(stats).filter(key => key.startsWith('threat_type_')).length === 0 && (
            <p className="text-gray-500">No threat data available.</p>
          )}
        </div>
      </div>
    </div>
  );
};

export default Dashboard;