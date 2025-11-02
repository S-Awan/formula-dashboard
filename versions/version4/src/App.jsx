import React, { useState } from 'react';
import Navbar from './components/Navbar';
import Dashboard from './components/Dashboard';

function App() {
  // set up state
  const [refreshKey, setRefreshKey] = useState(0);

  // function to handle successful upload
  const handleUploadSuccess = () => {
    setRefreshKey(oldKey => oldKey + 1);
  };

  return (
    <div className="App">
  
      <Navbar onUploadSuccess={handleUploadSuccess} />
      
      <Dashboard key={refreshKey} />
    </div>
  );
}

export default App;