import React from 'react'
import { Link, Outlet, useLocation } from 'react-router-dom'
import { useAuth } from './auth'

export function Layout() {
  const { setToken } = useAuth()
  const { pathname } = useLocation()
  const NavLink = ({ to, label }: { to: string; label: string }) => (
    <Link
      to={to}
      className={`block px-4 py-2 rounded hover:bg-slate-200 ${pathname === to ? 'bg-slate-200 font-semibold' : ''}`}
    >
      {label}
    </Link>
  )
  return (
    <div className="min-h-screen">
      <header className="border-b p-4 flex items-center justify-between">
        <h1 className="text-xl font-bold">SmartDash</h1>
        <button className="text-sm text-red-600" onClick={() => setToken(null)}>Logout</button>
      </header>
      <div className="grid grid-cols-12">
        <aside className="col-span-2 border-r p-4 space-y-2">
          <nav className="mt-2 space-y-1">
            <NavLink to="/" label="Dashboard" />
            <NavLink to="/upload" label="Upload" />
            <NavLink to="/datasets" label="Datasets" />
            <NavLink to="/analyze" label="Analysis" />
            <NavLink to="/visualize" label="Visualize" />
            <NavLink to="/reports" label="Reports" />
          </nav>
        </aside>
        <main className="col-span-10 p-6">
          <Outlet />
        </main>
      </div>
    </div>
  )
}