export default function EscalationList({ escalations }: { escalations: any[] }) {
  if (!escalations || escalations.length === 0)
    return <div className="bg-white rounded shadow px-4 py-2">No escalations found.</div>;
  return (
    <div className="overflow-x-auto">
      <table className="min-w-full text-sm border">
        <thead>
          <tr>
            <th className="border px-2">Escalation ID</th>
            <th className="border px-2">Reason</th>
            <th className="border px-2">Status</th>
            <th className="border px-2">Created</th>
          </tr>
        </thead>
        <tbody>
          {escalations.map((e) => (
            <tr key={e.escalationId}>
              <td className="border px-2">{e.escalationId}</td>
              <td className="border px-2">{e.reason}</td>
              <td className="border px-2">{e.status}</td>
              <td className="border px-2">{new Date(e.createdAt).toLocaleString()}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
