import React, { useState, useEffect } from 'react';
import axios from 'axios';
import MapDashboard from './components/MapDashboard';
import ReportForm from './components/ReportForm';
import TrendsDisplay from './components/TrendsDisplay';
import './App.css';

const API_URL = 'http://127.0.0.1:5000';

function App() {
  const [reports, setReports] = useState([]);

  // Function to fetch all reports (citizen + social) for the map
  const fetchAllReports = async () => {
    try {
      const response = await axios.get(`${API_URL}/reports`);
      setReports(response.data);
    } catch (error) {
      console.error("Failed to fetch reports for map", error);
    }
  };

  useEffect(() => {
    fetchAllReports(); // Fetch on initial load
  }, []);

  return (
    <div className="app-container">
      <div className="sidebar">
        <ReportForm onReportSubmit={fetchAllReports} apiUrl={API_URL} />
        <TrendsDisplay apiUrl={API_URL} />
      </div>
      <div className="main-content">
        <MapDashboard reports={reports} />
      </div>
    </div>
  );
}

export default App;