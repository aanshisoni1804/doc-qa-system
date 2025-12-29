import React from "react";
import { Button } from "react-bootstrap";

function Header({ toggleTheme, darkMode }) {
  return (
    <div className={`d-flex justify-content-between align-items-center px-4 py-2 ${darkMode ? "bg-black text-white" : "bg-primary text-white"}`}>
      <h5 className="mb-0 fw-bold">🧾 IntelliDoc Assistant</h5>
      <Button onClick={toggleTheme} variant="light" className="btn-sm">
        {darkMode ? "🌞 Light Mode" : "🌙 Dark Mode"}
      </Button>
    </div>
  );
}

export default Header;
