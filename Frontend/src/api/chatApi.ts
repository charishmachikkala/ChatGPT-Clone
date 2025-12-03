import axios from "axios";

const BASE_URL = "http://localhost:8001";
const SESSION_URL = `${BASE_URL}/session`;
const CONV_URL = `${BASE_URL}/conversation`;

export const createSession = async () => {
  const res = await axios.post(`${SESSION_URL}/id`, { name: "Admin", password: "admin" });
  return res.data;
};

export const newChat = async (sessionId: string, userMessage: string) => {
  const res = await axios.post(`${CONV_URL}/start/${sessionId}`, { input: userMessage });
  return res.data;
};

export const getSessionConversations = async (sessionId: string) => {
  const res = await axios.get(`${CONV_URL}/session/${sessionId}/all`);
  return res.data; 
};