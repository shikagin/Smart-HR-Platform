import React, { useEffect, useState } from "react";
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend,
  LineElement,
  PointElement,
} from "chart.js";
import { Bar, Line } from "react-chartjs-2";

// Registering required components for Chart.js
ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend,
  LineElement,
  PointElement
);

function Dashboard() {
  // State for tracking general employee statistics
  const [stats, setStats] = useState({
    totalEmployees: 50,
    totalAbsents: 8,
    totalPresents: 40,
    totalDelays: 2,
  });

  useEffect(() => {
    // Mock fetch simulation for stats
    const fetchStats = async () => {
      try {
        // Replace this with your real API call
        const response = await fetch("");
        const data = await response.json();
        setStats({
          totalEmployees: data.totalEmployees || 50,
          totalAbsents: data.totalAbsents || 8,
          totalPresents: data.totalPresents || 40,
          totalDelays: data.totalDelays || 2,
        });
      } catch (error) {
        console.error("Error fetching stats:", error);
      }
    };
    fetchStats();
  }, []); // Fetch data only on initial render

  // Data for the bar chart
  const barChartData = {
    labels: ["Presence", "Absence", "Delays"],
    datasets: [
      {
        label: "Employee Stats",
        data: [stats.totalPresents, stats.totalAbsents, stats.totalDelays],
        backgroundColor: ["#92BFFF", "#96E2D6", "#9F9FF8"], // Custom colors
        borderRadius: 5, // Rounded bars
      },
    ],
  };

  // Data for the line chart
  const lineChartData = {
    labels: ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
    datasets: [
      {
        label: "Attendance Prediction",
        data: [42, 43, 41, 45, 44], // Example weekly prediction data
        borderColor: "#92BFFF", // Line color
        backgroundColor: "#96E2D6", // Background fill color
        pointBackgroundColor: "#9F9FF8", // Point colors
        tension: 0.4, // Curve tension
      },
    ],
  };

  return (
    <div className="bg-[#F5F5F5] h-auto pl-72 pt-24 pr-14 pb-10">
      {/* Main container for dashboard */}
      <div className="bg-white rounded-2xl h-auto p-10 flex flex-col w-full">
        <p className="font-bold text-2xl mb-6 font-roboto">General Statistics</p>

        {/* Cards displaying summary stats */}
        <div className="grid grid-cols-4 gap-4 mb-8">
          {/* Total Employees */}
          <div className="bg-[#92BFFF] text-white rounded-lg p-4 shadow-md">
            <p className="text-lg font-medium">Total Employees</p>
            <p className="text-3xl font-bold">{stats.totalEmployees}</p>
          </div>
          {/* Total Absents */}
          <div className="bg-[#96E2D6] text-white rounded-lg p-4 shadow-md">
            <p className="text-lg font-medium">Total Absents</p>
            <p className="text-3xl font-bold">{stats.totalAbsents}</p>
          </div>
          {/* Total Presents */}
          <div className="bg-[#9F9FF8] text-white rounded-lg p-4 shadow-md">
            <p className="text-lg font-medium">Total Presents</p>
            <p className="text-3xl font-bold">{stats.totalPresents}</p>
          </div>
          {/* Total Delays */}
          <div className="bg-[#92BFFF] text-white rounded-lg p-4 shadow-md">
            <p className="text-lg font-medium">Total Delays</p>
            <p className="text-3xl font-bold">{stats.totalDelays}</p>
          </div>
        </div>

        {/* Charts section */}
        <div className="grid grid-cols-2 gap-8 mb-8">
          {/* Bar chart */}
          <div className="bg-white rounded-lg shadow-lg p-6">
            <Bar data={barChartData} options={{ responsive: true }} />
          </div>
          {/* Line chart */}
          <div className="bg-white rounded-lg shadow-lg p-6">
            <Line data={lineChartData} options={{ responsive: true }} />
          </div>
        </div>

        {/* Table showing mock employee data */}
        <div className="bg-white rounded-lg shadow-lg p-6">
          <table className="w-full border-collapse border border-gray-200 text-left">
            <thead className="bg-[#92BFFF] text-white">
              <tr>
                <th className="p-4 border border-gray-200">Employee Name</th>
                <th className="p-4 border border-gray-200">Status</th>
                <th className="p-4 border border-gray-200">Arrival Time</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td className="p-4 border border-gray-200">Alice</td>
                <td className="p-4 border border-gray-200">Present</td>
                <td className="p-4 border border-gray-200">9:00 AM</td>
              </tr>
              <tr>
                <td className="p-4 border border-gray-200">Bob</td>
                <td className="p-4 border border-gray-200">Absent</td>
                <td className="p-4 border border-gray-200">-</td>
              </tr>
              <tr>
                <td className="p-4 border border-gray-200">Charlie</td>
                <td className="p-4 border border-gray-200">Late</td>
                <td className="p-4 border border-gray-200">9:30 AM</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}

export default Dashboard;
