export default function ModeToggle({ mode, setMode }) {
  return (
    <div className="my-2">
      <button
        onClick={() => setMode("quick")}
        className={mode === "quick" ? "bg-blue-500 text-white p-2" : "p-2"}
      >
        Quick Mode
      </button>
      <button
        onClick={() => setMode("deep")}
        className={mode === "deep" ? "bg-green-500 text-white p-2 ml-2" : "p-2 ml-2"}
      >
        Deep Mode
      </button>
    </div>
  );
}
