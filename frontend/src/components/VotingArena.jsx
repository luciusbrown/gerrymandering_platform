import React, { useEffect } from 'react'
import { useGameStore } from '@/store'
import ErrorAlert from '@/components/ErrorAlert'

const VotingArena = () => {
  const {
    loading,
    error,
    matchups,
    currentIndex,
    submitting,
    score,
    clearError,
    loadMatchups,
    submitVote,
  } = useGameStore()

  useEffect(() => {
    loadMatchups()
  }, [loadMatchups])

  if (loading) {
    return (
      <div className="min-h-full bg-gradient-to-br from-purple-50 to-pink-50 flex items-center justify-center px-4">
        <div className="text-center">
          <div className="relative w-16 h-16 mx-auto mb-4">
            <div className="absolute inset-0 rounded-full border-4 border-gray-200"></div>
            <div className="absolute inset-0 rounded-full border-4 border-transparent border-t-purple-500 animate-spin"></div>
          </div>
          <p className="text-gray-600 text-lg font-medium">
            Loading voting matchups...
          </p>
        </div>
      </div>
    )
  }

  if (currentIndex >= matchups.length) {
    return (
      <div className="min-h-full bg-gradient-to-br from-purple-50 to-pink-50 flex items-center justify-center px-4">
        <div className="text-center max-w-md">
          <div className="text-6xl mb-4">🎉</div>
          <h2 className="text-3xl font-bold text-gray-900 mb-2">
            Thanks for Playing!
          </h2>
          <p className="text-gray-600 mb-6">
            You've completed all available matchups. Your votes have been
            recorded and will help improve our gerrymandering detection model.
          </p>
          <button
            onClick={() => loadMatchups()}
            className="px-6 py-3 bg-purple-600 hover:bg-purple-700 text-white font-semibold rounded-lg transition-colors"
          >
            Load More Matchups
          </button>
        </div>
      </div>
    )
  }

  const currentMatchup = matchups[currentIndex]

  return (
    <div className="min-h-full bg-gradient-to-br from-purple-50 to-pink-50 py-8 px-4">
      <div className="max-w-6xl mx-auto">
        <div className="mb-8 text-center">
          <h1 className="text-4xl font-bold text-gray-900 mb-2">Voting Arena</h1>
          <p className="text-lg text-gray-600">
            Help us identify gerrymandering by comparing districts
          </p>
        </div>

        {error && <ErrorAlert message={error} onDismiss={clearError} />}

        {currentMatchup && (
          <div>
            <div className="mb-6">
              <div className="bg-white rounded-lg shadow p-4 text-center">
                <div className="flex justify-between items-center mb-2 px-2">
                  <p className="text-sm font-medium text-gray-600">
                    Matchup {currentIndex + 1} of {matchups.length}
                  </p>
                  <p className="text-sm font-bold text-gray-800">
                    Score: <span className="text-green-600">{score.correct} Correct</span> | <span className="text-red-500">{score.incorrect} Incorrect</span>
                  </p>
                </div>
                <div className="w-full bg-gray-200 rounded-full h-2 mt-2 overflow-hidden">
                  <div
                    className="bg-purple-600 h-full transition-all"
                    style={{
                      width: `${((currentIndex) / matchups.length) * 100}%`,
                    }}
                  ></div>
                </div>
              </div>
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
              <DistrictCard
                district={currentMatchup.district_a}
                index="A"
                matchupId={currentMatchup.id}
                onVote={submitVote}
                disabled={submitting}
              />
              <DistrictCard
                district={currentMatchup.district_b}
                index="B"
                matchupId={currentMatchup.id}
                onVote={submitVote}
                disabled={submitting}
              />
            </div>

            <div className="text-center">
              <p className="text-gray-600">
                {submitting ? (
                  <span className="flex items-center justify-center gap-2">
                    <div className="w-4 h-4 border-2 border-purple-600 border-t-transparent rounded-full animate-spin"></div>
                    Recording your vote...
                  </span>
                ) : (
                  'Click a district to vote'
                )}
              </p>
            </div>
          </div>
        )}
      </div>
    </div>
  )
}

const DistrictCard = ({ district, index, matchupId, onVote, disabled }) => {
  const handleVote = async (voteType) => {
    if (disabled) return
    await onVote(district.id, voteType)
  }

  return (
    <div className="bg-white rounded-lg shadow-lg overflow-hidden">
      <div className="relative bg-gray-200 h-64">
        {district.image_url ? (
          <img
            src={district.image_url}
            alt={`District ${index}`}
            className="w-full h-full object-contain p-2"
          />
        ) : (
          <div className="w-full h-full flex items-center justify-center text-gray-400">
            <span className="text-lg">District {index}</span>
          </div>
        )}
        <div className="absolute top-4 left-4 bg-black bg-opacity-50 text-white px-3 py-1 rounded">
          District {index}
        </div>
      </div>

      <div className="p-6 space-y-4">
        {district.state && (
          <div>
            <p className="text-sm text-gray-600">State</p>
            <p className="text-lg font-semibold text-gray-900">
              {district.state}
            </p>
          </div>
        )}

        {district.district_number && (
          <div>
            <p className="text-sm text-gray-600">District Number</p>
            <p className="text-lg font-semibold text-gray-900">
              {district.district_number}
            </p>
          </div>
        )}

        <div className="border-t pt-4 space-y-2">
          <p className="text-sm font-semibold text-gray-700 mb-3">
            Compared to District {index === 'A' ? 'B' : 'A'}, is this one:
          </p>

          <button
            onClick={() => handleVote('more_gerrymandered_absolute')}
            disabled={disabled}
            className={`w-full py-2 px-4 rounded-lg font-semibold text-sm transition-colors text-left ${
              disabled
                ? 'bg-gray-100 text-gray-400 cursor-not-allowed'
                : 'bg-red-100 text-red-700 hover:bg-red-200 active:bg-red-300'
            }`}
          >
            🚫 More Gerrymandered & Actually Gerrymandered
          </button>

          <button
            onClick={() => handleVote('more_gerrymandered_relative')}
            disabled={disabled}
            className={`w-full py-2 px-4 rounded-lg font-semibold text-sm transition-colors text-left ${
              disabled
                ? 'bg-gray-100 text-gray-400 cursor-not-allowed'
                : 'bg-orange-100 text-orange-700 hover:bg-orange-200 active:bg-orange-300'
            }`}
          >
            ⚠️ More Gerrymandered, but overall Fair
          </button>
        </div>
      </div>
    </div>
  )
}

export default VotingArena
