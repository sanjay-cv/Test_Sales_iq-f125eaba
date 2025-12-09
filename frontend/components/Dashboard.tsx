"use client";
import { useEffect, useState } from "react";
import { getStats, getCases, getEscalations, getSystemStatus } from "../lib/api";
import CaseList from "./CaseList";
import EscalationList from "./EscalationList";

export default function Dashboard() {
  const [stats, setStats] = useState<any>(null);
  const [cases, setCases] = useState<any[]>([]);
  const [escalations, setEscalations] = useState<any[]>([]);
  const [system, setSystem] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function fetchAll() {
      setLoading(true);
      const [statsVal, caseVals, escVals, sysStatus] = await Promise.all([
        getStats(),
        getCases(),
        getEscalations(),
        getSystemStatus(),
      ]);
      setStats(statsVal);
      setCases(caseVals);
      setEscalations(escVals);
      setSystem(sysStatus);
      setLoading(false);
    }
    fetchAll();
  }, []);

  if (loading) return <div className="p-6">Loading...</div>;

  return (
    <div className="max-w-6xl mx-auto py-8 grid grid-cols-1 md:grid-cols-2 gap-8">
      <div>
        <h1 className="text-2xl font-bold mb-4">Dashboard</h1>
        <div className="grid grid-cols-2 gap-3 mb-6">
          <div className="bg-white shadow rounded px-4 py-3">
            <div className="text-gray-600 text-sm">Open Cases</div>
            <div className="font-bold text-lg">{stats.openCases ?? "-"}</div>
          </div>
          <div className="bg-white shadow rounded px-4 py-3">
            <div className="text-gray-600 text-sm">Active Agents</div>
            <div className="font-bold text-lg">{stats.activeAgents ?? "-"}</div>
          </div>
        </div>
        <CaseList cases={cases} />
      </div>
      <div>
        <h2 className="font-bold text-xl mb-2">Escalations</h2>
        <EscalationList escalations={escalations} />
        <div className="mt-8">
          <h2 className="font-bold text-lg mb-2">System Status</h2>
          <div className="bg-gray-200 rounded p-2">
            {system.system}, Neo4j: {system.neo4j_connected ? "Connected" : "ERROR"} <br />
            <span className={`px-2 mt-1 py-1 rounded text-xs ${
              system.kill_switch?.enabled ? "bg-red-500 text-white" : "bg-green-500 text-white"
            }`}>
              Kill Switch: {system.kill_switch?.enabled ? "ENGAGED" : "OK"}
            </span>
            {system.kill_switch?.enabled && (
              <div className="text-sm text-red-700 mt-1">Reason: {system.kill_switch?.reason}</div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
