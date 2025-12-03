import { useState } from "react";
import {
  createSession,
  newChat,
  getSessionConversations,
} from "../api/chatApi";
import { MessageSquarePlus, Images, Search } from "lucide-react";
import { useNavigate } from "react-router-dom";


interface SidebarProps {
  onSelectSession: (sessionId: string, convs: any[]) => void;
}

export function SideBar({ onSelectSession }: SidebarProps) {
  const [sessions, setSessions] = useState<{ session_id: string }[]>([]);
  const [showTooltip, setShowTooltip] = useState(false);

  const navigate = useNavigate();

  const handleNewSession = async () => {
    const sessionData = await createSession();
    const convData = await newChat(sessionData.session_id, "");
    setSessions([{ session_id: sessionData.session_id }, ...sessions]);
    onSelectSession(sessionData.session_id, [convData]);
  };

  const handleSessionClick = async (sessionId: string) => {
    const convs = await getSessionConversations(sessionId);
    onSelectSession(sessionId, convs);
  };

  return (
    <div className="flex flex-col h-full w-40 bg-gray-100 p-7 gap-2">
      <div className="flex flex-row gap-2">
        <button
          className="rounded-lg"
          onClick={handleNewSession}
          onMouseEnter={() => setShowTooltip(true)}
          onMouseLeave={() => setShowTooltip(false)}
        >
          <MessageSquarePlus/>
        </button>
        {showTooltip && <h5>New Chat</h5>}
      </div>

      <div className="flex flex-row gap-2">
        <button
          onClick={() => navigate("/library")}
          className="rounded-lg"
          onMouseEnter={() => setShowTooltip(true)}
          onMouseLeave={() => setShowTooltip(false)}
        >
          <Images />
        </button>
        {showTooltip && <h5>Library</h5>}
      </div>

      <div className="flex flex-row gap-2">
        <button
          onMouseEnter={() => setShowTooltip(true)}
          onMouseLeave={() => setShowTooltip(false)}
        >
          <Search />
        </button>
        {showTooltip && <h5>Search</h5>}
      </div>

      <ul>
        {sessions.map((s) => (
          <li key={s.session_id}>
            <button
              onClick={() => handleSessionClick(s.session_id)}
              className="w-full text-left pt-4 hover:bg-gray-300 rounded"
            >
              Session: {s.session_id}
            </button>
          </li>
        ))}
      </ul>
    </div>
  );
}
