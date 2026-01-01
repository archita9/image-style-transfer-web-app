import React, { useRef } from 'react';

const UploadBox = ({ title, image, onImageChange }) => {
    const fileInputRef = useRef(null);

    const handleFileChange = (e) => {
        const file = e.target.files[0];
        if (file) {
            onImageChange(file);
        }
    };

    const handleDrop = (e) => {
        e.preventDefault();
        const file = e.dataTransfer.files[0];
        if (file) {
            onImageChange(file);
        }
    };

    const preventDefault = (e) => e.preventDefault();

    return (
        <div className="card">
            <h3>{title}</h3>
            <div
                className="upload-area"
                onClick={() => fileInputRef.current.click()}
                onDragOver={preventDefault}
                onDragEnter={preventDefault}
                onDrop={handleDrop}
            >
                {image ? (
                    <img src={URL.createObjectURL(image)} alt={title} className="preview-image" />
                ) : (
                    <div>
                        <p>Click or Drag Image Here</p>
                        <span style={{ fontSize: '2rem' }}>+</span>
                    </div>
                )}
                <input
                    type="file"
                    ref={fileInputRef}
                    style={{ display: 'none' }}
                    accept="image/*"
                    onChange={handleFileChange}
                />
            </div>
        </div>
    );
};

export default UploadBox;
