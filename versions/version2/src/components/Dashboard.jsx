import React, { useState, useEffect } from 'react';
import TelemetryChart from './TelemetryChart';

const Dashboard = () => {
    // 1. We set up state to hold our telemetry data
  const [telemetryData, setTelemetryData] = useState([]);

  // 2. We use useEffect to fetch data when the component mounts
  useEffect(() => {
    const fetchData = async () => {
      try {
        // Fetch data from our Flask backend
        const response = await fetch('http://127.0.0.1:5000/api/telemetry');
        const data = await response.json();
        // Once we have the data, update our state
        setTelemetryData(data);
      } catch (error) {
        console.error("Error fetching telemetry data:", error);
      }
    };

    fetchData(); 
  }, []); 

  // 3. We render multiple TelemetryChart components for different metrics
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