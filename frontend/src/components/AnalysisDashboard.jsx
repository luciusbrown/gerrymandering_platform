import React from 'react'
import { useAnalysisStore } from '@/store'
import ImageUploader from '@/components/ImageUploader'
import ResultsDisplay from '@/components/ResultsDisplay'
import ErrorAlert from '@/components/ErrorAlert'

const AnalysisDashboard = () => {
  const { result, loading, error, clearError } = useAnalysisStore()

  return (
    <div className="min-h-full bg-gradient-to-br from-blue-50 to-indigo-50 py-12 px-4">
      <div className="max-w-4xl mx-auto">
        <div className="mb-8">
          <h1 className="text-4xl font-bold text-gray-900 mb-2">
            District Analysis
          </h1>
          <p className="text-lg text-gray-600">
            Upload a district map to analyze for gerrymandering characteristics
          </p>
        </div>

        {error && <ErrorAlert message={error} onDismiss={clearError} />}

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          <div>
            <ImageUploader />
          </div>

          <div>
            {loading && <LoadingState />}
            {result && !loading && <ResultsDisplay result={result} />}
            {!loading && !result && <EmptyState />}
          </div>
        </div>
      </div>
    </div>
  )
}

const LoadingState = () => (
  <div className="bg-white rounded-lg shadow-lg p-8">
    <div className="space-y-4">
      <div className="flex items-center justify-center">
        <div className="relative w-16 h-16">
          <div className="absolute inset-0 rounded-full border-4 border-gray-200"></div>
          <div className="absolute inset-0 rounded-full border-4 border-transparent border-t-blue-500 animate-spin"></div>
        </div>
      </div>
      <p className="text-center text-gray-600 font-medium">
        Analyzing district...
      </p>
      <p className="text-center text-sm text-gray-500">
        This may take a few moments
      </p>
    </div>
  </div>
)

const EmptyState = () => (
  <div className="bg-white rounded-lg shadow-lg p-8 text-center">
    <div className="mb-4 text-6xl">📊</div>
    <h3 className="text-xl font-semibold text-gray-800 mb-2">
      Upload to Begin Analysis
    </h3>
    <p className="text-gray-600">
      Use the uploader on the left to analyze a district map
    </p>
  </div>
)

export default AnalysisDashboard
