import React, { useState, useEffect } from "react";
import SummaryBox from "./components/SummaryBox";
import ChatBox from "./components/ChatBox";
import UploadSection from "./components/UploadSection";

function App() {
  const [uploaded, setUploaded] = useState(false);
  const [summary, setSummary] = useState("");
  const [fileName, setFileName] = useState("");
  const [darkMode, setDarkMode] = useState(false); // 🌙 theme toggle

  // 🌘 Apply dark class on root HTML element
  useEffect(() => {
    const root = window.document.documentElement;
    if (darkMode) {
      root.classList.add("dark");
    } else {
      root.classList.remove("dark");
    }
  }, [darkMode]);

  return (
    <div className="min-h-screen bg-white dark:bg-gray-900 text-black dark:text-white transition-colors duration-300">
      {/* 🔘 Theme toggle button */}
      <div className="flex justify-end px-6 py-4">
        <button
          onClick={() => setDarkMode(!darkMode)}
          className="text-sm bg-gray-200 dark:bg-gray-700 text-black dark:text-white px-4 py-2 rounded shadow-md"
        >
          {darkMode ? "☀ Light Mode" : "🌙 Dark Mode"}
        </button>
      </div>

      {/* 🔽 Main Section */}
      <div className="max-w-3xl mx-auto py-8 px-4">
        {!uploaded ? (
          <UploadSection
            setSummary={setSummary}
            setUploaded={setUploaded}
            setFileName={setFileName}
          />
        ) : (
          <>
            <SummaryBox summary={summary} fileName={fileName} />
            <ChatBox />
          </>
        )}
      </div>
    </div>
  );
}

export default App;
