import React, { useState } from 'react';

// Navbar component with file upload functionality
const Navbar = ({ onUploadSuccess }) => {
  const [isUploading, setIsUploading] = useState(false);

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

    // --- NEW ERROR HANDLING ---
    // If the response is not "ok" (like a 500 error)
    if (!response.ok) {
      // Try to read the JSON error body from the server
      const errorData = await response.json();
      // Throw a new, more specific error
      throw new Error(errorData.error || 'Unknown server error');
    }
    // --- END NEW ERROR HANDLING ---

    const result = await response.json();
    console.log('Upload successful:', result);

    onUploadSuccess();

  } catch (error) {
    // This will now log the *real* error message from the Python server
    console.error('Error uploading file:', error.message);
  } finally {
    setIsUploading(false);
    event.target.value = null;
  }
};

  return (
    <nav className="navbar">
      <h1>Dartmouth Formula Racing Telemetry</h1>
      <div className="upload-section">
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