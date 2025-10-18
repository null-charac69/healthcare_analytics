import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Navbar from './components/Navbar';
import Home from './pages/Home';
import BrainMRI from './pages/BrainMRI';
import ChestXRay from './pages/ChestXRay';
import PatientOutcome from './pages/PatientOutcome';
import Dashboard from './pages/Dashboard';

function App() {
  return (
    <Router basename={process.env.PUBLIC_URL}>
      <div className="min-h-screen bg-gray-100">
        <Navbar />
        <main className="container mx-auto px-4 py-8">
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/brain-mri" element={<BrainMRI />} />
            <Route path="/chest-xray" element={<ChestXRay />} />
            <Route path="/patient-outcome" element={<PatientOutcome />} />
            <Route path="/dashboard" element={<Dashboard />} />
          </Routes>
        </main>
      </div>
    </Router>
  );
}

export default App;