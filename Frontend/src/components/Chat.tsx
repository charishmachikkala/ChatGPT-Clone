import { useState, useEffect } from "react";
import { newChat } from "../api/chatApi";

interface Conversation {
  conv_id: string;
  user_prompt: string;
  bot_prompt: string;
}

interface ChatProps {
  sessionId: string;
  initialHistory?: Conversation[];
}

export function Chat({ sessionId, initialHistory = [] }: ChatProps) {
  const [history, setHistory] = useState<Conversation[]>(initialHistory);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const [lastConvId, setLastConvId] = useState<string | null>(
    initialHistory.length > 0
      ? initialHistory[initialHistory.length - 1].conv_id
      : null
  );

  useEffect(() => {
    setHistory(initialHistory);
    setLastConvId(
      initialHistory.length > 0
        ? initialHistory[initialHistory.length - 1].conv_id
        : null
    );
  }, [initialHistory]);

  const handleSend = async () => {
    if (!input.trim()) return;

    setLoading(true);

    const tempEntry: Conversation = {
      conv_id: "",
      user_prompt: input,
      bot_prompt: "...",
    };

    setHistory((prev) => [...prev, tempEntry]);

    try {
      const data = await newChat(sessionId, input);

      setHistory((prev) =>
        prev.map((msg, idx) =>
          idx === prev.length - 1
            ? {
                conv_id: data.conv_id,
                user_prompt: input,
                bot_prompt: data.bot_prompt,
              }
            : msg
        )
      );
    } catch (err) {
      console.error(err);

      setHistory((prev) =>
        prev.map((msg, idx) =>
          idx === prev.length - 1
            ? { ...msg, bot_prompt: "Error connecting to server" }
            : msg
        )
      );
    }

    setInput("");
    setLoading(false);
  };

  return (
    <div className="flex flex-col h-full p-4 relative">
      <div className="flex-1 overflow-auto space-y-3 mb-16">
        {history.map((entry, idx) => (
          <div key={idx} className="space-y-1">
            <div className="text-gray-700 font-semibold">You:</div>
            <div className="p-2 bg-blue-100 rounded">{entry.user_prompt}</div>
            <div className="text-gray-700 font-semibold">Bot:</div>
            <div className="p-2 bg-gray-200 rounded">{entry.bot_prompt}</div>
          </div>
        ))}
      </div>

      <div className="absolute bottom-4 left-0 right-0 flex  gap-2 px-4">
        <input
          className="flex-grow p-2 border rounded-2xl "
          placeholder="Type your message..."
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && handleSend()}
        />
        <button
          onClick={handleSend}
          className="px-4 py-2 bg-blue-600 text-white rounded-3xl"
        >
          {loading ? "Sending..." : "Send"}
        </button>
      </div>
    </div>
  );
}
