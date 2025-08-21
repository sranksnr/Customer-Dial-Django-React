import React from 'react';
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import CommercialTermsForm from './components/CommercialTermsForm';
import './App.css';

function App() {
  return (
    <BrowserRouter>
      <div className="App">
        <header className="App-header">
          <h1>Business Confirmation Flow - Open Mineral</h1>
          <p>Step 2: Commercial Terms</p>
        </header>
        <main className="container">
          <Routes>
            <Route path="/" element={<CommercialTermsForm />} />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  );
}

export default App; 