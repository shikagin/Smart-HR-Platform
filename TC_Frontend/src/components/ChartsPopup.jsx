import React from "react";
import { PolarArea } from "react-chartjs-2";
import {
  Chart as ChartJS,
  RadialLinearScale,
  ArcElement,
  Tooltip,
  Legend,
} from "chart.js";

ChartJS.register(RadialLinearScale, ArcElement, Tooltip, Legend);

const ChartsPopup = ({ isVisible, onClose, WorkingDays, Leave, Overtime, Abscences }) => {
  if (!isVisible) return null;

  const data = {
    labels: ["Working Days", "Leave", "Overtime", "Absences"],
    datasets: [
      {
        label: "Attendance Stats",
        data: [WorkingDays, Leave, Overtime, Abscences],
        backgroundColor: ["#92BFFF", "#96E2D6", "#9F9FF8", "#FFB6C1"],
        borderColor: ["#5A9EE8", "#65CAB8", "#7C7CF0", "#FF7F7F"],
        borderWidth: 1,
      },
    ],
  };

  const options = {
    responsive: true,
    plugins: {
      legend: {
        position: "top",
      },
      title: {
        display: true,
        text: "Attendance Chart",
      },
    },
  };

  return (
    <div className="fixed inset-0 flex items-center justify-center z-50 pointer-events-none">
      <div className="bg-white p-6 rounded-lg shadow-lg w-full max-w-lg h-[70vh] z-60 pointer-events-auto relative">
        <h2 className="text-lg font-bold text-center mb-4">Attendance Stats</h2>

        <div className="w-full h-64 mb-6">
          <PolarArea data={data} options={options} />
        </div>

        <button
          onClick={onClose}
          className="absolute bottom-6 right-4 font-bold bg-[#E3EDF9] text-[#4D587F] px-6 py-3 rounded-lg hover:bg-gray-300"
        >
          Close
        </button>
      </div>
    </div>
  );
};

export default ChartsPopup;
