// src/components/LoaderBar.jsx
import React from "react";

const LoaderBar = () => {
  return (
    <div className="w-full mt-4">
      <p className="text-center font-medium text-gray-700 dark:text-white mb-2">
        Generating Summary...
      </p>
      <div className="w-full bg-gray-300 rounded-full h-3 dark:bg-gray-700">
        <div className="bg-blue-600 h-3 rounded-full animate-pulse loader-bar" />
      </div>
    </div>
  );
};

export default LoaderBar;
