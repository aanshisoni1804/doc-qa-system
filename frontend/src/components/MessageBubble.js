import React from "react";

function MessageBubble({ message, sender, darkMode }) {
  return (
    <div className={`d-flex ${sender === "user" ? "justify-content-end" : "justify-content-start"}`}>
      <div
        className={`p-3 rounded-4 shadow-sm mb-2 d-inline-block ${
          sender === "user"
            ? "bg-primary text-white align-self-end"
            : `bg-light ${darkMode ? "text-dark" : "text-dark"}`
        }`}
        style={{ maxWidth: "70%" }}
      >
        {message}
      </div>
    </div>
  );
}

export default MessageBubble;
