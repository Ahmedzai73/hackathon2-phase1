export default function TestTailwind() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-500 to-purple-600 flex items-center justify-center p-8">
      <div className="bg-white rounded-lg shadow-2xl p-8 max-w-2xl">
        <h1 className="text-4xl font-bold text-gray-800 mb-4">
          🎨 Tailwind CSS Test
        </h1>
        
        <div className="space-y-4">
          <div className="bg-blue-100 border-l-4 border-blue-500 p-4 rounded">
            <p className="text-blue-700 font-semibold">
              ✅ If you can see colors and styling, Tailwind is working!
            </p>
          </div>

          <div className="grid grid-cols-3 gap-4">
            <div className="bg-red-500 text-white p-4 rounded-lg text-center">
              Red
            </div>
            <div className="bg-green-500 text-white p-4 rounded-lg text-center">
              Green
            </div>
            <div className="bg-blue-500 text-white p-4 rounded-lg text-center">
              Blue
            </div>
          </div>

          <button className="w-full bg-gradient-to-r from-purple-500 to-pink-500 text-white font-bold py-3 px-6 rounded-lg hover:from-purple-600 hover:to-pink-600 transition-all transform hover:scale-105 shadow-lg">
            Hover Me! 🚀
          </button>

          <div className="flex items-center justify-between bg-gray-100 p-4 rounded-lg">
            <span className="text-gray-700">Flexbox Test</span>
            <span className="bg-yellow-400 text-yellow-900 px-3 py-1 rounded-full text-sm font-semibold">
              Badge
            </span>
          </div>
        </div>

        <div className="mt-6 text-center">
          <a 
            href="/"
            className="text-blue-600 hover:text-blue-800 underline font-medium"
          >
            ← Back to Todo App
          </a>
        </div>
      </div>
    </div>
  );
}
