import React, { useEffect, useState } from 'react'
import { api } from './auth'
import { LineChart, Line, BarChart, Bar, XAxis, YAxis, Tooltip, CartesianGrid, PieChart, Pie, Cell, ScatterChart, Scatter } from 'recharts'

const COLORS = ['#8884d8', '#82ca9d', '#ffc658', '#ff7f50', '#00c49f']

export function Visualize() {
  const [datasets, setDatasets] = useState<any[]>([])
  const [datasetId, setDatasetId] = useState<number | null>(null)
  const [chartType, setChartType] = useState('bar')
  const [x, setX] = useState('')
  const [y, setY] = useState('')
  const [bins, setBins] = useState(10)
  const [data, setData] = useState<any[]>([])

  useEffect(() => {
    api.get('/datasets').then(r => {
      setDatasets(r.data)
      if (r.data[0]) {
        setDatasetId(r.data[0].id)
        setX(r.data[0].columns?.[0] || '')
        setY(r.data[0].columns?.[1] || '')
      }
    })
  }, [])

  async function run() {
    if (!datasetId) return
    const { data } = await api.post('/analysis/visualize', { dataset_id: datasetId, chart_type: chartType, x, y, bins })
    setData(data.data)
  }

  return (
    <div className="space-y-4">
      <h2 className="text-xl font-semibold">Visualize</h2>
      <div className="flex flex-wrap gap-2 items-center">
        <select className="border p-2 rounded" value={datasetId ?? ''} onChange={e => setDatasetId(Number(e.target.value))}>
          {datasets.map(d => <option key={d.id} value={d.id}>{d.name}</option>)}
        </select>
        <select className="border p-2 rounded" value={chartType} onChange={e => setChartType(e.target.value)}>
          <option value="bar">Bar</option>
          <option value="line">Line</option>
          <option value="scatter">Scatter</option>
          <option value="pie">Pie</option>
          <option value="histogram">Histogram</option>
        </select>
        <input className="border p-2 rounded" placeholder="X" value={x} onChange={e => setX(e.target.value)} />
        {chartType !== 'pie' && chartType !== 'histogram' && (
          <input className="border p-2 rounded" placeholder="Y" value={y} onChange={e => setY(e.target.value)} />
        )}
        {chartType === 'histogram' && (
          <input type="number" className="border p-2 rounded w-24" value={bins} onChange={e => setBins(Number(e.target.value))} />
        )}
        <button className="bg-blue-600 text-white px-3 py-2 rounded" onClick={run}>Run</button>
      </div>

      <div className="bg-white p-4 border rounded">
        {chartType === 'bar' && (
          <BarChart width={700} height={350} data={data}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey={x} /><YAxis /><Tooltip />
            <Bar dataKey={y} fill="#8884d8" />
          </BarChart>
        )}
        {chartType === 'line' && (
          <LineChart width={700} height={350} data={data}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey={x} /><YAxis /><Tooltip />
            <Line type="monotone" dataKey={y} stroke="#8884d8" />
          </LineChart>
        )}
        {chartType === 'scatter' && (
          <ScatterChart width={700} height={350}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey={x} name={x} /><YAxis dataKey={y} name={y} /><Tooltip />
            <Scatter data={data} fill="#8884d8" />
          </ScatterChart>
        )}
        {chartType === 'pie' && (
          <PieChart width={700} height={350}>
            <Pie data={data} dataKey="value" nameKey={x} cx="50%" cy="50%" outerRadius={120}>
              {data.map((_: any, index: number) => (
                <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
              ))}
            </Pie>
            <Tooltip />
          </PieChart>
        )}
        {chartType === 'histogram' && (
          <BarChart width={700} height={350} data={data}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="bin" /><YAxis /><Tooltip />
            <Bar dataKey="count" fill="#8884d8" />
          </BarChart>
        )}
      </div>
    </div>
  )
}