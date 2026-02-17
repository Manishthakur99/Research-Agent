import { useState } from "react";
import axios from "axios";

export default function Chat({ mode }) {
  const [query, setQuery] = useState("");
  const [messages, setMessages] = useState([]);

  const sendQuery = async () => {
    try {
      const res = await axios.post("http://127.0.0.1:8000/query", {
        query,
        mode
      });
      setMessages([...messages, { query, answer: res.data }]);
      setQuery("");
    } catch (err) {
      alert("Error connecting to backend: " + err.message);
    }
  };

  return (
    <div>
      <textarea
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        className="border p-2 w-full"
      />
      <button onClick={sendQuery} className="bg-blue-500 text-white p-2 mt-2">
        Send
      </button>
      <div className="mt-4">
        {messages.map((m, idx) => (
          <div key={idx} className="mb-3 border p-2">
            <p className="font-bold">Query:</p>
            <p>{m.query}</p>
            <p className="font-bold mt-1">Answer:</p>
            <pre>{JSON.stringify(m.answer, null, 2)}</pre>
          </div>
        ))}
      </div>
    </div>
  );
}
