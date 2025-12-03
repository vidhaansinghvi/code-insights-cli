import { useState, useRef } from "react";

export default function TerminalChat() {
  const [messages, setMessages] = useState([]);
  const [command, setCommand] = useState("");
  const terminalRef = useRef(null);

  const scrollDown = () => {
    if (terminalRef.current) {
      terminalRef.current.scrollTop = terminalRef.current.scrollHeight;
    }
  };

  const sendCommand = async () => {
    if (!command.trim()) return;

    console.log("Sending command to backend:", command);

    setMessages(prev => [...prev, { sender: "user", text: command }]);
    scrollDown();

    let response;

    try {
      response = await fetch("http://127.0.0.1:5001/ui", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ command }),
      });
    } catch (err) {
      console.error("Fetch failed:", err);
      setMessages(prev => [
        ...prev,
        { sender: "bot", text: "[error] cannot reach backend\n" },
      ]);
      return;
    }

    console.log("Backend status:", response.status);

    if (!response.body) {
      console.error("No response body (likely CORS or backend error)");
      return;
    }

    const reader = response.body.getReader();
    const decoder = new TextDecoder("utf-8");

    let botMessage = { sender: "bot", text: "" };
    setMessages(prev => [...prev, botMessage]);

    while (true) {
      const { value, done } = await reader.read();
      if (done) break;

      const chunk = decoder.decode(value);
      botMessage.text += chunk;

      setMessages(prev => {
        const updated = [...prev];
        updated[updated.length - 1] = { ...botMessage };
        return updated;
      });

      scrollDown();
    }

    setCommand("");
  };

  return (
    <div className="flex flex-col w-full h-full bg-black text-green-400 font-mono p-4 rounded-lg shadow-lg border border-gray-700">
      <div
        ref={terminalRef}
        className="flex-grow overflow-auto mb-4 p-3 bg-black border border-gray-700 rounded"
        style={{ whiteSpace: "pre-wrap" }}
      >
        {messages.map((msg, i) => (
          <div key={i} className={msg.sender === "user" ? "text-blue-400" : "text-green-400"}>
            {msg.sender === "user" ? `> ${msg.text}` : msg.text}
          </div>
        ))}
      </div>

      <div className="flex">
        <input
          className="flex-grow bg-black border border-gray-600 p-2 text-green-300 outline-none rounded"
          value={command}
          onChange={e => setCommand(e.target.value)}
          placeholder="Type a command..."
          onKeyDown={e => e.key === "Enter" && sendCommand()}
        />
        <button
          onClick={sendCommand}
          className="ml-2 px-4 py-2 bg-green-600 hover:bg-green-500 text-black font-bold rounded"
        >
          Run
        </button>
      </div>
    </div>
  );
}
