import React, { useState } from "react";
import axios from "axios";

const UploadSection = ({ setSummary, setUploaded, setFileName }) => {
  const [file, setFile] = useState(null);
  const [progress, setProgress] = useState(0);
  const [loading, setLoading] = useState(false);

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
  };

  const handleUpload = async () => {
    if (!file) return alert("Please select a file");

    const formData = new FormData();
    formData.append("file", file);

    setLoading(true);
    setProgress(0);

    let intervalId;

    intervalId = setInterval(() => {
      setProgress((prev) => {
        if (prev < 95) {
          return prev + 5;
        } else {
          clearInterval(intervalId);
          return prev;
        }
      });
    }, 300);

    try {
      const res = await axios.post("http://localhost:5000/upload", formData);
      setSummary(res.data.summary);
      setFileName(res.data.filename);
      setUploaded(true);
      setProgress(100);
    } catch (err) {
      console.error(err);
      alert("Upload failed");
      clearInterval(intervalId); // ❗ in case of failure
    } finally {
      setTimeout(() => {
        setLoading(false);
        setProgress(0);
      }, 800); // let the 100% loader show briefly
    }
  };

  return (
    <div className="flex flex-col items-center justify-center p-6 space-y-4 border rounded-xl bg-white dark:bg-gray-800 shadow-md w-full max-w-md mx-auto">
      <h2 className="text-xl font-semibold text-gray-700 dark:text-white">
        Upload a Document to Start
      </h2>

      <input
        type="file"
        accept="application/pdf"
        onChange={handleFileChange}
        className="text-sm text-gray-500 dark:text-gray-300"
      />

      <button
        onClick={handleUpload}
        className="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700"
        disabled={loading}
      >
        {loading ? "Uploading..." : "Upload"}
      </button>

      {loading && (
        <div className="w-full bg-gray-300 rounded h-2 mt-4 overflow-hidden">
          <div
            className="bg-blue-600 h-full transition-all duration-300 ease-linear"
            style={{ width: `${progress}%` }}
          ></div>
        </div>
      )}
    </div>
  );
};

export default UploadSection;
