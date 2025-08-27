import React, { useEffect, useState } from 'react'
import { api } from './auth'

export function Datasets() {
  const [datasets, setDatasets] = useState<any[]>([])
  useEffect(() => {
    api.get('/datasets').then(r => setDatasets(r.data)).catch(() => {})
  }, [])

  return (
    <div>
      <h2 className="text-xl font-semibold mb-4">Your Datasets</h2>
      <table className="min-w-full border">
        <thead>
          <tr className="bg-slate-100">
            <th className="p-2 border">Name</th>
            <th className="p-2 border">Rows</th>
            <th className="p-2 border">Columns</th>
            <th className="p-2 border">File</th>
            <th className="p-2 border">Created</th>
          </tr>
        </thead>
        <tbody>
          {datasets.map(d => (
            <tr key={d.id}>
              <td className="p-2 border">{d.name}</td>
              <td className="p-2 border">{d.num_rows}</td>
              <td className="p-2 border">{d.num_columns}</td>
              <td className="p-2 border">{d.original_filename}</td>
              <td className="p-2 border">{new Date(d.created_at).toLocaleString()}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}