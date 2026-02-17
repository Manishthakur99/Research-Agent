import { useState } from "react";

function App() {
  const [query, setQuery] = useState("");
  const [response, setResponse] = useState("");

  const handleSubmit = async () => {
    const res = await fetch("http://127.0.0.1:8000/query", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ query }),
    });
    const data = await res.json();
    setResponse(data.result);
  };

  return (
    <div style={{ padding: "2rem" }}>
      <h1>Local AI Chat</h1>
      <input
        type="text"
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        placeholder="Type your question..."
        style={{ width: "300px" }}
      />
      <button onClick={handleSubmit}>Ask</button>
      <div style={{ marginTop: "1rem" }}>
        <strong>Answer:</strong> {response}
      </div>
    </div>
  );
}

export default App;
