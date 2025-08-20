type Props = { result: any | null };

export default function ResultsView({ result }: Props) {
  if (!result) return null;
  const { distance_m, heatmap_png_path, meta, job_id } = result;
  return (
    <div className="max-w-3xl mx-auto p-6 bg-white rounded-2xl shadow mt-6">
      <h2 className="text-xl font-semibold mb-3">Results</h2>
      <p className="mb-2 text-sm text-gray-600">Sport: {meta?.sport}</p>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <img
          src={`http://localhost:8000${heatmap_png_path}`}
          alt="Heatmap"
          className="w-full rounded"
        />
        <div className="space-y-2">
          <div className="p-3 border rounded">
            <div className="font-medium mb-1">Running Distance (m)</div>
            {Object.entries(distance_m).map(([name, m]) => (
              <div key={name} className="flex justify-between">
                <span>{name}</span><span>{m as any}</span>
              </div>
            ))}
          </div>
          <div className="text-xs text-gray-500">
            Job ID: {job_id}
          </div>
        </div>
      </div>
    </div>
  );
}
