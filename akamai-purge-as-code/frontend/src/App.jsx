import React, { useState } from 'react';
import axios from 'axios';

function App() {
  const [env, setEnv] = useState('production');
  const [url, setUrl] = useState('');
  const [message, setMessage] = useState('');

  const handlePurge = async () => {
    setMessage('Submitting...');
    try {
      const response = await axios.post('http://localhost:8000/purge', {
        type: 'url',
        env: env,
        objects: [url],
      });
      setMessage('✅ Purge submitted successfully');
    } catch (error) {
      setMessage(`❌ Error: ${error.response?.data?.detail || error.message}`);
    }
  };

  return (
    <div style={{ padding: '2rem', fontFamily: 'Arial' }}>
      <h1>Akamai Purge Tool</h1>
      <div style={{ marginBottom: '1rem' }}>
        <label>Environment: </label>
        <select value={env} onChange={(e) => setEnv(e.target.value)}>
          <option value="production">Production</option>
          <option value="staging">Staging</option>
        </select>
      </div>
      <div style={{ marginBottom: '1rem' }}>
        <label>URL to purge: </label><br />
        <input
          type="text"
          value={url}
          onChange={(e) => setUrl(e.target.value)}
          style={{ width: '400px', padding: '0.5rem' }}
        />
      </div>
      <button onClick={handlePurge} style={{ padding: '0.5rem 1rem' }}>Purge</button>
      <div style={{ marginTop: '1rem', color: 'green' }}>{message}</div>
    </div>
  );
}

export default App;
