import React, { useEffect, useState } from 'react'
import { api } from './auth'

export function Reports() {
  const [datasets, setDatasets] = useState<any[]>([])
  const [datasetId, setDatasetId] = useState<number | null>(null)
  const [title, setTitle] = useState('Analysis Report')

  useEffect(() => {
    api.get('/datasets').then(r => {
      setDatasets(r.data)
      if (r.data[0]) setDatasetId(r.data[0].id)
    })
  }, [])

  async function download() {
    if (!datasetId) return
    const res = await api.post('/reports/pdf', { dataset_id: datasetId, title, include_summary: true, include_charts: false }, { responseType: 'blob' })
    const url = window.URL.createObjectURL(new Blob([res.data]))
    const a = document.createElement('a')
    a.href = url
    a.download = `report_${datasetId}.pdf`
    a.click()
    window.URL.revokeObjectURL(url)
  }

  if (!datasets.length) return <div>No datasets yet. Upload one first.</div>

  return (
    <div className="space-y-4">
      <h2 className="text-xl font-semibold">Reports</h2>
      <div className="flex gap-2 items-center">
        <select className="border p-2 rounded" value={datasetId ?? ''} onChange={e => setDatasetId(Number(e.target.value))}>
          {datasets.map(d => <option key={d.id} value={d.id}>{d.name}</option>)}
        </select>
        <input className="border p-2 rounded" value={title} onChange={e => setTitle(e.target.value)} />
        <button className="bg-blue-600 text-white px-3 py-2 rounded" onClick={download}>Download PDF</button>
      </div>
    </div>
  )
}