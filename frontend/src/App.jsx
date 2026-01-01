import React, { useState } from 'react';
import UploadBox from './components/UploadBox';

function App() {
  const [contentImage, setContentImage] = useState(null);
  const [styleImage, setStyleImage] = useState(null);
  const [resultImage, setResultImage] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleStylize = async () => {
    if (!contentImage || !styleImage) {
      alert("Please upload both content and style images.");
      return;
    }

    setLoading(true);
    setError(null);
    setResultImage(null);

    const formData = new FormData();
    formData.append('content', contentImage);
    formData.append('style', styleImage);

    try {
      const response = await fetch('http://localhost:5000/stylize', {
        method: 'POST',
        body: formData,
      });

      if (!response.ok) {
        throw new Error(`Error: ${response.statusText}`);
      }

      const blob = await response.blob();
      const imageUrl = URL.createObjectURL(blob);
      setResultImage(imageUrl);
    } catch (err) {
      console.error(err);
      setError("Failed to stylize image. Ensure backend is running.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="App">
      <h1 style={{ textAlign: 'center', marginBottom: '2rem' }}>
        Neural Style Transfer
      </h1>

      <div className="grid-container">
        <UploadBox
          title="Content Image"
          image={contentImage}
          onImageChange={setContentImage}
        />
        <UploadBox
          title="Style Image"
          image={styleImage}
          onImageChange={setStyleImage}
        />
      </div>

      <div style={{ textAlign: 'center' }}>
        <button
          className="btn-primary"
          onClick={handleStylize}
          disabled={loading || !contentImage || !styleImage}
        >
          {loading ? 'Stylizing...' : 'Apply Style'}
        </button>
      </div>

      {loading && (
        <div style={{ marginTop: '2rem', textAlign: 'center' }}>
          <div className="loading-spinner"></div>
          <p>This may take a few seconds...</p>
        </div>
      )}

      {error && (
        <div style={{ marginTop: '2rem', color: '#ff6b6b', textAlign: 'center' }}>
          {error}
        </div>
      )}

      {resultImage && (
        <div className="result-container card" style={{ width: 'fit-content', margin: '2rem auto' }}>
          <h3>Result</h3>
          <img src={resultImage} alt="Stylized Result" className="preview-image" style={{ maxHeight: '400px' }} />
          <div style={{ marginTop: '1rem' }}>
            <a href={resultImage} download="stylized_image.jpg">
              <button>Download Image</button>
            </a>
          </div>
        </div>
      )}
    </div>
  );
}

export default App;
