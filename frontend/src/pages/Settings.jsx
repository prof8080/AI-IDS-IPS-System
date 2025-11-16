// frontend/src/pages/Settings.jsx
import React from 'react';

const Settings = () => {
  return (
    <div>
      <h1 className="text-3xl font-bold leading-tight text-gray-900 mb-6">System Settings</h1>
      <div className="bg-white shadow overflow-hidden rounded-lg p-6">
        <h2 className="text-xl font-semibold mb-4">Detection Engine Configuration</h2>
        <div className="space-y-4">
          <div>
            <label htmlFor="interface" className="block text-sm font-medium text-gray-700">
              Network Interface for Capture
            </label>
            <input
              type="text"
              id="interface"
              defaultValue="eth0"
              className="mt-1 block w-full border border-gray-300 rounded-md shadow-sm p-2"
            />
            <p className="mt-2 text-sm text-gray-500">
              The network interface (e.g., eth0, wlan0, lo) to monitor for packets.
            </p>
          </div>
          <div>
            <label htmlFor="model" className="block text-sm font-medium text-gray-700">
              Active ML Model
            </label>
            <select
              id="model"
              className="mt-1 block w-full border border-gray-300 rounded-md shadow-sm p-2"
            >
              <option>Deep Neural Network (DNN)</option>
              <option>Random Forest (Fallback)</option>
            </select>
          </div>
          <button
            className="px-4 py-2 bg-indigo-600 text-white font-semibold rounded-md shadow-md hover:bg-indigo-700 transition duration-150"
          >
            Save Settings
          </button>
        </div>
      </div>
    </div>
  );
};

export default Settings;