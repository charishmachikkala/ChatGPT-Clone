import { useState } from "react";
import { SideBar } from "../SideBar";
import { Chat } from "../Chat";

import { Outlet } from "react-router-dom";
import gpt_logo from "../../assets/gpt_logo.png";

export function Layout() {
  const [sidebarOpen, setSidebarOpen] = useState(true);
  const [selectedSession, setSelectedSession] = useState<string>("");
  const [conversations, setConversations] = useState<any[]>([]);

  const handleSelectSession = (sessionId: string, convs: any[]) => {
    setSelectedSession(sessionId);
    setConversations(convs);
  };

  return (
    <div className="flex h-screen ">
      {sidebarOpen && <SideBar onSelectSession={handleSelectSession}></SideBar>}

      <div className="flex-1 relative">
        <button
          className="absolute top-4 left-4 z-50"
          onClick={() => setSidebarOpen(!sidebarOpen)}
        >
          <img src={gpt_logo} className="w-13 h-11" />
        </button>
        <Outlet />
        <div className="pl-20 ml-4">
          {selectedSession && (
            <Chat sessionId={selectedSession} initialHistory={conversations} />
          )}
        </div>
      </div>
    </div>
  );
}
