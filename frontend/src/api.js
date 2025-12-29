const BASE_URL = "http://localhost:5000";

export const uploadFile = async (file) => {
  const formData = new FormData();
  formData.append("file", file);

  const res = await fetch(`${BASE_URL}/upload`, {
    method: "POST",
    body: formData,
  });

  return await res.json();
};

export const getSummary = async () => {
  const res = await fetch(`${BASE_URL}/get-summary`);
  return await res.json();
};

export const askQuestion = async (query) => {
  const res = await fetch(`${BASE_URL}/ask`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ query }),
  });

  return await res.json();
};
