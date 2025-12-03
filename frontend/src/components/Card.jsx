export default function Card({ title, children }) {
  return (
    <div className="bg-white rounded-xl p-6 shadow-sm border border-gray-200">
      <h2 className="text-xl font-semibold text-blue-900 mb-3">{title}</h2>
      {children}
    </div>
  );
}
