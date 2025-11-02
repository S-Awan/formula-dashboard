import React from 'react';
import TelemetryChart from './TelemetryChart';
// Import our mock data
import telemetryData from '../data/mockTelemetryData.json';

const Dashboard = () => {
  return (
    <main className="dashboard">
      <TelemetryChart
        data={telemetryData}
        title="Speed over Time"
        dataKey="speed"
        stroke="#8884d8"
      />
      <TelemetryChart
        data={telemetryData}
        title="G-Force over Time"
        dataKey="gForce"
        stroke="#82ca9d"
      />
      <TelemetryChart
        data={telemetryData}
        title="Battery Voltage over Time"
        dataKey="voltage"
        stroke="#ffc658"
      />
    </main>
  );
};

export default Dashboard;