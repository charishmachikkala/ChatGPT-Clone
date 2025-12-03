// src/components/SideElements.tsx
import { NavLink, useNavigate } from "react-router-dom";

export function SideElements() {
    const navigate = useNavigate();
    const handleChatClick = ()=>{
        navigate("/chat");
    }
    return (
        <div className="flex flex-col gap-3 mt-6 ml-2 text-gray-600 font-semibold">
            <ul>
                <li className="flex flex-col">
                    <button onClick={handleChatClick}>New Chat</button>
                    <NavLink to="library" className={({isActive})=>isActive?"text-blue-400":""}>Library</NavLink>
                </li>
            </ul>
            
        </div>
    );
}
