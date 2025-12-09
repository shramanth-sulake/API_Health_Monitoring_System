import { useState, useEffect } from 'react';
import './index.css';
import StatusCard from './components/StatusCard';

const API_BASE_URL = 'http://localhost:8000';

function App() {
  const [apiStatuses, setApiStatuses] = useState([]);
  const [loading, setLoading] = useState(true);
  const [lastUpdate, setLastUpdate] = useState(null);

  const fetchHealthStatus = async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/api/health`);
      const data = await response.json();
      setApiStatuses(data);
      setLastUpdate(new Date());
      setLoading(false);
    } catch (error) {
      console.error('Error fetching health status:', error);
      setLoading(false);
    }
  };

  useEffect(() => {
    // Initial fetch
    fetchHealthStatus();

    // Poll every 10 seconds
    const interval = setInterval(fetchHealthStatus, 10000);

    return () => clearInterval(interval);
  }, []);

  return (
    <div className="container">
      <div className="header">
        <h1>🔍 API Health Monitor</h1>
        <p>Real-time monitoring of your critical APIs</p>
      </div>

      {loading ? (
        <div className="loading">Loading API status...</div>
      ) : (
        <>
          <div className="dashboard">
            {apiStatuses.length > 0 ? (
              apiStatuses.map((api, index) => (
                <StatusCard key={index} api={api} />
              ))
            ) : (
              <div className="loading">No APIs configured for monitoring</div>
            )}
          </div>

          {lastUpdate && (
            <div className="last-checked">
              Dashboard last updated: {lastUpdate.toLocaleString()}
            </div>
          )}
        </>
      )}
    </div>
  );
}

export default App;
