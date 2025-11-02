import React, { useState } from 'react';

const Navbar = ({ onUploadSuccess }) => {
  const [isUploading, setIsUploading] = useState(false);
  const [isClearing, setIsClearing] = useState(false);

  // This function runs when the user selects a file
  const handleFileChange = async (event) => {
    const file = event.target.files[0];
    if (!file) return;

    setIsUploading(true);

    const formData = new FormData();
    formData.append('telemetryFile', file);

    try {
      const response = await fetch('http://127.0.0.1:5000/api/upload', {
        method: 'POST',
        body: formData,
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.error || 'Unknown server error');
      }

      const result = await response.json();
      console.log('Upload successful:', result);
      
      onUploadSuccess();

    } catch (error) {
      console.error('Error uploading file:', error.message);
    } finally {
      setIsUploading(false);
      event.target.value = null;
    }
  };

  // FUNCTION TO CLEAR DATA
  const handleClearData = async () => {
    // 1. Ask the user to confirm
    if (!window.confirm("Are you sure you want to delete ALL telemetry data? This cannot be undone.")) {
      return;
    }

    setIsClearing(true);
    try {
      // 2. Call our new DELETE endpoint
      const response = await fetch('http://127.0.0.1:5000/api/telemetry', {
        method: 'DELETE',
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.error || 'Unknown server error');
      }
      
      const result = await response.json();
      console.log('Clear successful:', result);

      // 3. Call the same refresh function to update the charts
      onUploadSuccess();

    } catch (error) {
      console.error('Error clearing data:', error.message);
    } finally {
      setIsClearing(false);
    }
  };

  return (
    <nav className="navbar">
      <h1>Dartmouth Formula Racing Telemetry</h1>
      <div className="upload-section">
        <button 
          className="custom-file-clear" 
          onClick={handleClearData} 
          disabled={isClearing}
        >
          {isClearing ? 'Clearing...' : 'Clear Data'}
        </button>
        <label htmlFor="file-upload" className="custom-file-upload">
          {isUploading ? 'Uploading...' : 'Upload CSV'}
        </label>
        <input 
          id="file-upload" 
          type="file" 
          accept=".csv" 
          onChange={handleFileChange} 
          disabled={isUploading} 
        />
      </div>
    </nav>
  );
};

export default Navbar;