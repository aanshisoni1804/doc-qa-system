import React from "react";

const SummaryBox = ({ summary, fileName }) => {
  return (
    <div className="bg-white dark:bg-gray-800 p-6 rounded-xl shadow-md mt-8">
      <h2 className="text-xl font-semibold text-gray-800 dark:text-white mb-4">
        Summary of <span className="text-blue-600 dark:text-blue-400">{fileName || "Document"}</span>:
      </h2>

      <p className="text-gray-700 dark:text-gray-300 leading-relaxed whitespace-pre-line">
        {summary || "No summary available."}
      </p>
    </div>
  );
};

export default SummaryBox;
