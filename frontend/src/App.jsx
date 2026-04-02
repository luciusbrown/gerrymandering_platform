import React from 'react'
import { BrowserRouter, Routes, Route, Link } from 'react-router-dom'
import MapExplorer from '@/components/MapExplorer'
import AnalysisDashboard from '@/components/AnalysisDashboard'
import VotingArena from '@/components/VotingArena'

const App = () => {
  return (
    <BrowserRouter>
      <div className="flex flex-col h-screen">
        <nav className="bg-white shadow-md">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div className="flex justify-between items-center h-16">
              <Link to="/" className="flex items-center gap-2 hover:opacity-80 transition-opacity">
                <div className="text-2xl">🗺️</div>
                <h1 className="text-xl font-bold text-gray-900">
                  Gerrymandering ID
                </h1>
              </Link>

              <div className="flex gap-6">
                <NavLink to="/map">Explorer</NavLink>
                <NavLink to="/analyze">ML Analysis</NavLink>
                <NavLink to="/game">Voting Game</NavLink>
              </div>
            </div>
          </div>
        </nav>

        <main className="flex-1 overflow-y-auto">
          <Routes>
            <Route path="/map" element={<MapExplorer />} />
            <Route path="/analyze" element={<AnalysisDashboard />} />
            <Route path="/game" element={<VotingArena />} />
            <Route path="/" element={<HomePage />} />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  )
}

const NavLink = ({ to, children }) => (
  <Link
    to={to}
    className="text-gray-700 hover:text-gray-900 font-medium transition-colors"
  >
    {children}
  </Link>
)

const HomePage = () => (
  <div className="min-h-full py-16 bg-gradient-to-br from-blue-50 to-indigo-50 flex items-center justify-center px-4">
    <div className="text-center max-w-2xl">
      <div className="text-6xl mb-6">🗳️</div>
      <h1 className="text-5xl font-bold text-gray-900 mb-4">
        Gerrymandering Identification Platform
      </h1>
      <p className="text-xl text-gray-600 mb-8">
        Explore congressional districts, analyze new maps with our ML model, and
        help crowdsource fairness data through our voting game.
      </p>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
        <Feature
          icon="🗺️"
          title="Explorer"
          description="View all districts with fairness scores"
          href="/map"
        />
        <Feature
          icon="📊"
          title="Analysis"
          description="Upload maps for detailed analysis"
          href="/analyze"
        />
        <Feature
          icon="🎮"
          title="Voting Game"
          description="Help train our fairness model"
          href="/game"
        />
      </div>

      <div className="bg-white rounded-lg shadow-lg p-8">
        <h2 className="text-2xl font-bold text-gray-900 mb-4">
          About Gerrymandering
        </h2>
        <p className="text-gray-700 leading-relaxed">
          Gerrymandering is the manipulation of electoral district boundaries to
          favor one political party. This platform uses machine learning and
          geometric algorithms to identify and visualize potentially unfair
          districts. By exploring, analyzing, and voting on districts, you help
          advance research on fairness in democratic representation.
        </p>
      </div>
    </div>
  </div>
)

const Feature = ({ icon, title, description, href }) => (
  <Link
    to={href}
    className="bg-white rounded-lg shadow hover:shadow-lg transition-shadow p-6 text-center hover:bg-blue-50"
  >
    <div className="text-4xl mb-4">{icon}</div>
    <h3 className="text-lg font-bold text-gray-900 mb-2">{title}</h3>
    <p className="text-gray-600">{description}</p>
  </Link>
)

export default App
