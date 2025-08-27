import React, { useState } from 'react'
import { api } from './auth'

export function Upload() {
  const [name, setName] = useState('')
  const [file, setFile] = useState<File | null>(null)
  const [message, setMessage] = useState('')

  async function handleUpload(e: React.FormEvent) {
    e.preventDefault()
    if (!file) return
    const form = new FormData()
    form.append('name', name)
    form.append('file', file)
    try {
      await api.post('/datasets/upload', form)
      setMessage('Uploaded successfully')
      setName('')
      setFile(null)
    } catch (err: any) {
      setMessage(err?.response?.data?.detail || 'Upload failed')
    }
  }

  return (
    <div className="max-w-xl">
      <h2 className="text-xl font-semibold mb-4">Upload Dataset</h2>
      <form onSubmit={handleUpload} className="space-y-3">
        <input className="w-full border p-2 rounded" placeholder="Dataset name" value={name} onChange={e => setName(e.target.value)} />
        <input className="w-full border p-2 rounded" type="file" accept=".csv,.xlsx,.xls,.json" onChange={e => setFile(e.target.files?.[0] || null)} />
        <button className="bg-blue-600 text-white px-4 py-2 rounded">Upload</button>
      </form>
      {message && <div className="mt-3 text-sm">{message}</div>}
    </div>
  )
}