import { getPDF, getHTML, getCSV } from "../api/reports";
import Card from "../components/Card";

export default function Reports() {
  return (
    <div className="p-8 bg-gray-50 min-h-screen space-y-8">
      <h1 className="text-3xl font-bold text-blue-900 mb-6">
        Reports & Exports
      </h1>

      <Card title="Generate Reports">
        <div className="flex flex-col gap-4 mt-4">

          <button
            onClick={getPDF}
            className="w-full px-6 py-3 bg-blue-600 text-white rounded-lg shadow hover:bg-blue-700 transition"
          >
            Download PDF Report
          </button>

          <button
            onClick={getHTML}
            className="w-full px-6 py-3 bg-green-600 text-white rounded-lg shadow hover:bg-green-700 transition"
          >
            Download HTML Report
          </button>

          <button
            onClick={getCSV}
            className="w-full px-6 py-3 bg-gray-700 text-white rounded-lg shadow hover:bg-gray-800 transition"
          >
            Download CSV Export
          </button>

        </div>
      </Card>
    </div>
  );
}
