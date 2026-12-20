import React from 'react';
import { useNavigate } from 'react-router-dom';
import { Navbar } from '../components/Navbar';
import { ReportUploadBox } from '../components/ReportUploadBox';
import { useApp } from '../hooks/AppContext';

export const UploadPage: React.FC = () => {
  const navigate = useNavigate();
  const { t } = useApp();

  return (
    <div className="relative min-h-screen bg-[#031525] text-[#F5FAFF] pt-24 pb-16 px-4 sm:px-6 overflow-x-hidden">
      <Navbar isLanding />

      {/* Preserved 3D Animated Background Video */}
      <video
        autoPlay
        loop
        muted
        playsInline
        preload="auto"
        src="/media/hero-bg.mp4"
        className="fixed inset-0 w-full h-full object-cover z-0 pointer-events-none"
      />
      <div className="fixed inset-0 z-[1] pointer-events-none bg-gradient-to-r from-[#031525]/85 via-[#031525]/55 to-[#031525]/35" />

      <main className="relative z-10 max-w-3xl mx-auto space-y-6">
        <div className="space-y-1.5">
          <h1 className="font-heading text-3xl font-bold">{t('uploadTitle')}</h1>
          <p className="text-sm text-slate-300">{t('uploadSub')}</p>
        </div>

        <ReportUploadBox variant="dark" onAnalysed={() => navigate('/dashboard')} />

        <p className="text-xs text-slate-300 text-center pt-2">{t('disclaimer')}</p>
      </main>
    </div>
  );
};
