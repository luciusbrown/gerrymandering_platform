import React, { useState } from 'react'
import { useMapStore } from '@/store'
import DistrictDetailView from '@/components/DistrictDetailView'

// Mock districts data
const MOCK_DISTRICTS = [
  { id: 'CA-13', state: 'CA', number: 13, fairness: 0.35 },
  { id: 'TX-03', state: 'TX', number: 3, fairness: 0.72 },
  { id: 'NC-01', state: 'NC', number: 1, fairness: 0.25 },
  { id: 'FL-05', state: 'FL', number: 5, fairness: 0.68 },
  { id: 'PA-07', state: 'PA', number: 7, fairness: 0.40 },
  { id: 'OH-16', state: 'OH', number: 16, fairness: 0.88 },
]

const MapExplorer = () => {
  const { selectedDistrict, selectDistrict, clearSelection } = useMapStore()
  const [filter, setFilter] = useState('all')

  const getColor = (fairness) => {
    if (fairness < 0.35) return 'bg-red-500'
    if (fairness < 0.65) return 'bg-amber-400'
    return 'bg-green-600'
  }

  const getLabel = (fairness) => {
    if (fairness < 0.35) return 'Likely Gerrymandered'
    if (fairness < 0.65) return 'Moderate'
    return 'Fair'
  }

  const filteredDistricts = MOCK_DISTRICTS.filter((d) => {
    if (filter === 'all') return true
    if (filter === 'gerrymandered') return d.fairness < 0.35
    if (filter === 'moderate') return d.fairness >= 0.35 && d.fairness < 0.65
    if (filter === 'fair') return d.fairness >= 0.65
    return true
  })

  return (
    <div className="flex h-full gap-4 p-6 bg-gray-50">
      {/* Districts Grid */}
      <div className="flex-1 overflow-auto">
        <div className="mb-6">
          <h1 className="text-3xl font-bold text-gray-900 mb-4">District Explorer</h1>
          
          <div className="flex gap-2">
            {['all', 'gerrymandered', 'moderate', 'fair'].map((f) => (
              <button
                key={f}
                onClick={() => setFilter(f)}
                className={`px-4 py-2 rounded font-medium transition-colors ${
                  filter === f
                    ? 'bg-blue-600 text-white'
                    : 'bg-white text-gray-700 hover:bg-gray-100'
                }`}
              >
                {f.charAt(0).toUpperCase() + f.slice(1)}
              </button>
            ))}
          </div>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {filteredDistricts.map((district) => (
            <button
              key={district.id}
              onClick={() => selectDistrict(district.id)}
              className={`p-4 rounded-lg text-left transition-all ${
                selectedDistrict === district.id
                  ? 'ring-2 ring-blue-500 shadow-lg'
                  : 'bg-white shadow hover:shadow-lg'
              }`}
            >
              <div className="flex items-start justify-between mb-3">
                <div>
                  <p className="font-bold text-gray-900">{district.id}</p>
                  <p className="text-sm text-gray-600">
                    State: {district.state} | District: {district.number}
                  </p>
                </div>
                <div
                  className={`w-12 h-12 rounded-full flex items-center justify-center text-white font-bold ${getColor(
                    district.fairness
                  )}`}
                >
                  {(district.fairness * 100).toFixed(0)}%
                </div>
              </div>
              <p className="text-xs text-gray-600">{getLabel(district.fairness)}</p>
            </button>
          ))}
        </div>

        {filteredDistricts.length === 0 && (
          <div className="text-center py-12">
            <p className="text-gray-500 text-lg">No districts match this filter</p>
          </div>
        )}
      </div>

      {/* Detail Panel */}
      {selectedDistrict && <DistrictDetailView />}

      {!selectedDistrict && (
        <div className="hidden lg:flex w-80 flex-col gap-4">
          <div className="bg-white rounded-lg shadow p-4">
            <h3 className="font-bold text-gray-800 mb-3">Fairness Score Legend</h3>
            <div className="space-y-2 text-sm">
              <div className="flex items-center gap-3">
                <div className="w-6 h-6 rounded-full bg-red-500"></div>
                <span className="text-gray-700">Likely Gerrymandered (0-34%)</span>
              </div>
              <div className="flex items-center gap-3">
                <div className="w-6 h-6 rounded-full bg-amber-400"></div>
                <span className="text-gray-700">Moderate (35-64%)</span>
              </div>
              <div className="flex items-center gap-3">
                <div className="w-6 h-6 rounded-full bg-green-600"></div>
                <span className="text-gray-700">Fair (65-100%)</span>
              </div>
            </div>
          </div>

          <div className="bg-blue-50 border border-blue-200 rounded-lg p-4">
            <p className="text-sm text-blue-800">
              <span className="font-semibold">Tip:</span> Click any district to see
              detailed geometric metrics and ML predictions.
            </p>
          </div>
        </div>
      )}
    </div>
  )
}

export default MapExplorer
