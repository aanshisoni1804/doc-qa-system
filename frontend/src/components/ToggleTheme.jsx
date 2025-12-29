import React, { useEffect, useState } from "react";
import { Moon, Sun } from "lucide-react";

function ToggleTheme() {
  const [theme, setTheme] = useState("light");

  useEffect(() => {
    const localTheme = localStorage.getItem("theme");
    if (localTheme) {
      setTheme(localTheme);
      document.documentElement.classList.toggle("dark", localTheme === "dark");
    }
  }, []);

  const toggleTheme = () => {
    const newTheme = theme === "light" ? "dark" : "light";
    setTheme(newTheme);
    localStorage.setItem("theme", newTheme);
    document.documentElement.classList.toggle("dark", newTheme === "dark");
  };

  return (
    <div className="absolute top-4 right-4 cursor-pointer z-50">
      {theme === "light" ? (
        <Moon onClick={toggleTheme} className="text-black w-6 h-6" />
      ) : (
        <Sun onClick={toggleTheme} className="text-white w-6 h-6" />
      )}
    </div>
  );
}

export default ToggleTheme;
