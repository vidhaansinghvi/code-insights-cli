import { useState, useRef } from "react";

export default function ChatUI() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [files, setFiles] = useState([]);
  const chatRef = useRef(null);

  const scrollDown = () => {
    if (chatRef.current) {
      chatRef.current.scrollTop = chatRef.current.scrollHeight;
    }
  };

  const downloadText = (text, filename) => {
    const blob = new Blob([text], { type: "text/plain" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = filename || "output.txt";
    a.click();
    URL.revokeObjectURL(url);
  };

  const sendMessage = async () => {
    if (!input.trim() && files.length === 0) return;

    const userMsg = { sender: "user", text: input, files };
    setMessages(prev => [...prev, userMsg]);
    scrollDown();

    const response = await fetch("http://127.0.0.1:5001/ui", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ command: input }),
    });

    if (!response.body) {
      setMessages(prev => [...prev, { sender: "bot", text: "[error] No response" }]);
      return;
    }

    const reader = response.body.getReader();
    const decoder = new TextDecoder("utf-8");

    let botText = "";
    let botMessage = { sender: "bot", text: "", downloadable: false };
    setMessages(prev => [...prev, botMessage]);

    while (true) {
      const { value, done } = await reader.read();
      if (done) break;

      const chunk = decoder.decode(value);
      botText += chunk;

      botMessage.text = botText;
      setMessages(prev => {
        const updated = [...prev];
        updated[updated.length - 1] = { ...botMessage };
        return updated;
      });

      scrollDown();
    }

    botMessage.downloadable = true;
    setMessages(prev => {
      const updated = [...prev];
      updated[updated.length - 1] = botMessage;
      return updated;
    });

    setInput("");
    setFiles([]);
  };

  return (
    <div className="flex flex-col h-full bg-gray-900 text-white">
      {/* Chat Window */}
      <div
        ref={chatRef}
        className="flex-grow overflow-auto p-4 space-y-4"
      >
        {messages.map((msg, i) => (
          <div key={i} className={`flex ${msg.sender === "user" ? "justify-end" : "justify-start"}`}>
            <div className={`max-w-[75%] p-3 rounded-lg ${msg.sender === "user" ? "bg-blue-600" : "bg-gray-700"}`}>
              <div className="whitespace-pre-wrap">{msg.text}</div>

              {msg.downloadable && (
                <button
                  onClick={() => downloadText(msg.text, `response_${i}.txt`)}
                  className="mt-2 px-3 py-1 text-xs bg-green-600 hover:bg-green-500 rounded"
                >
                  Download Output
                </button>
              )}
            </div>
          </div>
        ))}
      </div>

      {/* Input Area */}
      <div className="border-t border-gray-700 p-3">
        <div className="flex items-center gap-3">
          {/* File Upload */}
          <input
            type="file"
            multiple
            className="text-sm"
            onChange={e => setFiles([...e.target.files])}
          />

          {/* Input Box */}
          <input
            className="flex-grow bg-gray-800 border border-gray-600 p-2 rounded outline-none"
            value={input}
            onChange={e => setInput(e.target.value)}
            placeholder="Type a message or command..."
            onKeyDown={e => e.key === "Enter" && sendMessage()}
          />

          <button
            onClick={sendMessage}
            className="px-4 py-2 bg-green-600 hover:bg-green-500 rounded font-bold"
          >
            Send
          </button>
        </div>
      </div>
    </div>
  );
}
