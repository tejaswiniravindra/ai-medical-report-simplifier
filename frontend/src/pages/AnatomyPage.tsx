import React from 'react';
import { useNavigate } from 'react-router-dom';
import { Navbar } from '../components/Navbar';
import { InteractiveAnatomyExplorer } from '../components/InteractiveAnatomyExplorer';

export const AnatomyPage: React.FC = () => {
  const navigate = useNavigate();
  return (
    <div className="min-h-screen bg-[#F4F8FC] dark:bg-[#031525] text-[#102A43] dark:text-[#F5FAFF] pt-20 pb-16 px-4 sm:px-6">
      <Navbar />
      <div className="max-w-7xl mx-auto space-y-5">
        <div>
          <h1 className="font-heading text-3xl font-bold">Interactive 3D Body Explorer</h1>
          <p className="text-sm text-[#627D98] dark:text-slate-300 mt-1">
            Rotate 360°, toggle anatomical layers, click organs to zoom in, and review related tests from your report.
          </p>
        </div>
        <InteractiveAnatomyExplorer onJumpToPage={() => navigate('/dashboard')} />
      </div>
    </div>
  );
};

