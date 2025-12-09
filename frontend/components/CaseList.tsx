import Link from "next/link";

export default function CaseList({ cases }: { cases: any[] }) {
  if (!cases || cases.length === 0)
    return (
      <div className="bg-white rounded shadow px-4 py-3">No cases found.</div>
    );
  return (
    <div>
      <h2 className="font-bold text-lg mb-1">Cases</h2>
      <div className="overflow-x-auto">
        <table className="min-w-full text-sm border">
          <thead>
            <tr>
              <th className="py-1 px-2 border">Case ID</th>
              <th className="py-1 px-2 border">Status</th>
              <th className="py-1 px-2 border">Confidence</th>
              <th className="py-1 px-2 border">Agent</th>
              <th className="py-1 px-2 border">Escalation</th>
              <th className="py-1 px-2 border">Created</th>
            </tr>
          </thead>
          <tbody>
            {cases.map((c) => (
              <tr key={c.caseId} className={c.status === "Escalated" ? "bg-yellow-50" : ""}>
                <td className="px-2 border">
                  <Link className="text-blue-700 underline" href={`/cases/${c.caseId}`}>{c.caseId}</Link>
                </td>
                <td className="border px-2">{c.status}</td>
                <td className="border px-2">{c.confidence.toFixed(2)}</td>
                <td className="border px-2">{c.handledBy}</td>
                <td className="border px-2">
                  {c.escalation ? c.escalation.status : "-"}
                </td>
                <td className="border px-2">{new Date(c.createdAt).toLocaleString()}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
