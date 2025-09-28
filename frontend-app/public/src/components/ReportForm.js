import React, { useState, useEffect } from 'react';
import axios from 'axios';

function ReportForm({ onReportSubmit, apiUrl }) {
  // State for form, location, and analysis
  const [location, setLocation] = useState(null);
  const [description, setDescription] = useState('');
  const [analysis, setAnalysis] = useState(null);

  // Get location on component mount
  useEffect(() => { /* ... geolocation logic ... */ }, []);
  
  // Analyze description as user types
  useEffect(() => {
    const analyzeDescription = async () => {
      if (description.length > 10) {
        const response = await axios.post(`${apiUrl}/analyze_text`, { text: description });
        setAnalysis(response.data);
      } else {
        setAnalysis(null);
      }
    };
    const timer = setTimeout(analyzeDescription, 500); // Debounce
    return () => clearTimeout(timer);
  }, [description, apiUrl]);

  const handleSubmit = async (e) => {
    e.preventDefault();
    const payload = {
      lat: location.lat,
      lon: location.lon,
      type: e.target.type.value,
      desc: description,
    };
    await axios.post(`${apiUrl}/citizen_report`, payload);
    alert('Report submitted!');
    onReportSubmit(); // Refresh the map data
    e.target.reset();
    setDescription('');
  };

  return (
    <div className="form-container">
      <h3>Submit a Report</h3>
      <form onSubmit={handleSubmit}>
        {/* ... form fields for type ... */}
        <textarea placeholder="Description..." value={description} onChange={(e) => setDescription(e.target.value)} required />
        {analysis && (
          <div className="analysis-box">
            <span>Confidence: {analysis.confidence} | Urgency: {analysis.urgency}</span>
          </div>
        )}
        <button type="submit" disabled={!location}>Submit</button>
      </form>
    </div>
  );
}

export default ReportForm;