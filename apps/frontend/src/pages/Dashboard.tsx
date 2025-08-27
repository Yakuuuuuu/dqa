import React, { useEffect, useState } from 'react'
import { api } from './auth'

export function Dashboard() {
  const [me, setMe] = useState<any>(null)
  const [datasetsCount, setDatasetsCount] = useState<number>(0)

  useEffect(() => {
    api.get('/auth/me').then(r => setMe(r.data)).catch(() => {})
    api.get('/datasets').then(r => setDatasetsCount(r.data.length)).catch(() => {})
  }, [])

  return (
    <div className="space-y-6">
      <h2 className="text-2xl font-semibold">Welcome{me?.full_name ? `, ${me.full_name}` : ''}</h2>
      <div className="grid grid-cols-3 gap-4">
        <div className="border rounded p-4">
          <div className="text-sm text-slate-500">Datasets</div>
          <div className="text-3xl font-bold">{datasetsCount}</div>
        </div>
        <div className="border rounded p-4">
          <div className="text-sm text-slate-500">Reports Generated</div>
          <div className="text-3xl font-bold">-</div>
        </div>
        <div className="border rounded p-4">
          <div className="text-sm text-slate-500">Last Login</div>
          <div className="text-3xl font-bold">-</div>
        </div>
      </div>
    </div>
  )
}