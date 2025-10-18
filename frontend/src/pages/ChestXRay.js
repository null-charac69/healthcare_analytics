import React, { useState } from 'react';
import { useDropzone } from 'react-dropzone';
import axios from 'axios';

function ChestXRay() {
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const onDrop = async (acceptedFiles) => {
    const file = acceptedFiles[0];
    if (!file) return;

    setLoading(true);
    setError(null);

    const formData = new FormData();
    formData.append('file', file);

    try {
      const response = await axios.post('http://localhost:8000/api/analyze/chest-xray', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      });
      setResult(response.data);
    } catch (err) {
      setError('Error analyzing image. Please try again.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'image/*': ['.jpeg', '.jpg', '.png', '.dcm'],
    },
    maxFiles: 1,
  });

  return (
    <div className="max-w-4xl mx-auto">
      <h1 className="text-3xl font-bold text-gray-900 mb-8">Chest X-Ray Analysis</h1>
      
      <div
        {...getRootProps()}
        className={`border-2 border-dashed rounded-lg p-12 text-center cursor-pointer
          ${isDragActive ? 'border-indigo-500 bg-indigo-50' : 'border-gray-300 hover:border-indigo-500'}`}
      >
        <input {...getInputProps()} />
        <div className="space-y-2">
          <svg className="mx-auto h-12 w-12 text-gray-400" stroke="currentColor" fill="none" viewBox="0 0 48 48">
            <path d="M28 8H12a4 4 0 00-4 4v20m32-12v8m0 0v8a4 4 0 01-4 4H12a4 4 0 01-4-4v-4m32-4l-3.172-3.172a4 4 0 00-5.656 0L28 28M8 32l9.172-9.172a4 4 0 015.656 0L28 28m0 0l4 4m4-24h8m-4-4v8m-12 4h.02" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
          </svg>
          <p className="text-gray-600">
            Drop your chest X-ray here, or click to select
          </p>
          <p className="text-sm text-gray-500">
            Supported formats: JPEG, PNG, DICOM
          </p>
        </div>
      </div>

      {loading && (
        <div className="mt-8 text-center">
          <div className="inline-block animate-spin rounded-full h-8 w-8 border-4 border-indigo-500 border-t-transparent"></div>
          <p className="mt-2 text-gray-600">Analyzing image...</p>
        </div>
      )}

      {error && (
        <div className="mt-8 p-4 bg-red-50 rounded-lg">
          <p className="text-red-600">{error}</p>
        </div>
      )}

      {result && (
        <div className="mt-8 p-6 bg-white rounded-lg shadow">
          <h2 className="text-xl font-semibold mb-4">Analysis Results</h2>
          <div className="grid grid-cols-2 gap-4">
            <div className="p-4 bg-gray-50 rounded">
              <p className="text-gray-600">Prediction</p>
              <p className="text-lg font-medium">{result.prediction}</p>
            </div>
            <div className="p-4 bg-gray-50 rounded">
              <p className="text-gray-600">Confidence</p>
              <p className="text-lg font-medium">{(result.confidence * 100).toFixed(2)}%</p>
            </div>
            <div className="p-4 bg-gray-50 rounded">
              <p className="text-gray-600">Pneumonia Probability</p>
              <p className="text-lg font-medium">{(result.pneumonia_probability * 100).toFixed(2)}%</p>
            </div>
            <div className="p-4 bg-gray-50 rounded">
              <p className="text-gray-600">Normal Probability</p>
              <p className="text-lg font-medium">{(result.normal_probability * 100).toFixed(2)}%</p>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

export default ChestXRay;