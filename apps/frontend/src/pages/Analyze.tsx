import React, { useEffect, useState } from 'react'
import { api } from './auth'

export function Analyze() {
  const [datasets, setDatasets] = useState<any[]>([])
  const [datasetId, setDatasetId] = useState<number | null>(null)
  const [summary, setSummary] = useState<any | null>(null)
  const [corr, setCorr] = useState<any | null>(null)

  useEffect(() => {
    api.get('/datasets').then(r => {
      setDatasets(r.data)
      if (r.data[0]) setDatasetId(r.data[0].id)
    })
  }, [])

  async function runSummary() {
    if (!datasetId) return
    const { data } = await api.post('/analysis/summary', { dataset_id: datasetId, cleaning: { handle_missing: 'ignore', handle_duplicates: 'drop' } })
    setSummary(data)
  }

  async function runCorrelation() {
    if (!datasetId) return
    const { data } = await api.post('/analysis/correlation', { dataset_id: datasetId })
    setCorr(data)
  }

  if (!datasets.length) return <div>No datasets yet. Upload one first.</div>

  return (
    <div className="space-y-4">
      <h2 className="text-xl font-semibold">Analysis</h2>
      <div className="flex gap-2 items-center">
        <select className="border p-2 rounded" value={datasetId ?? ''} onChange={e => setDatasetId(Number(e.target.value))}>
          {datasets.map(d => <option key={d.id} value={d.id}>{d.name}</option>)}
        </select>
        <button className="bg-blue-600 text-white px-3 py-2 rounded" onClick={runSummary}>Summary</button>
        <button className="bg-slate-700 text-white px-3 py-2 rounded" onClick={runCorrelation}>Correlation</button>
      </div>

      {summary && (
        <div>
          <h3 className="font-semibold mb-2">Summary Statistics</h3>
          <pre className="bg-slate-100 p-3 rounded overflow-auto max-h-96 text-sm">{JSON.stringify(summary, null, 2)}</pre>
        </div>
      )}

      {corr && (
        <div>
          <h3 className="font-semibold mb-2">Correlation</h3>
          <pre className="bg-slate-100 p-3 rounded overflow-auto max-h-96 text-sm">{JSON.stringify(corr, null, 2)}</pre>
        </div>
      )}
    </div>
  )
}