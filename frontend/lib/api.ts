import axios from "axios";
const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export async function getStats() {
  // For demo, we infer stats from cases
  const cases = await getCases();
  return {
    openCases: cases.filter((c) => c.status === "Open").length,
    activeAgents: 1, // TODO: Add real agent stats
  };
}

export async function getCases() {
  const res = await axios.get(`${API_URL}/cases/`, {
    headers: { Authorization: `Bearer dummy-jwt-token` },
  });
  return res.data;
}

export async function getEscalations() {
  const res = await axios.get(`${API_URL}/escalations/`, {
    headers: { Authorization: `Bearer dummy-jwt-token` },
  });
  return res.data;
}

export async function getSystemStatus() {
  const res = await axios.get(`${API_URL}/system/status`, {
    headers: { Authorization: `Bearer dummy-jwt-token` },
  });
  return res.data;
}
