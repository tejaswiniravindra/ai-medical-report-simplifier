import React from 'react';
import { useNavigate } from 'react-router-dom';
import { Upload, FileText } from 'lucide-react';
import { Navbar } from '../components/Navbar';
import { ReportAnalysisView } from '../components/ReportAnalysisView';
import { GraphicalAnalysisSection } from '../components/GraphicalAnalysisSection';
import { useApp } from '../hooks/AppContext';

export const DashboardPage: React.FC = () => {
  const navigate = useNavigate();
  const { activeReport, dashboardStats, clearActiveReport, t } = useApp();

  const handleUploadAnother = () => {
    clearActiveReport();
    navigate('/upload');
  };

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
      <div className="fixed inset-0 z-[1] pointer-events-none bg-gradient-to-r from-[#031525]/85 via-[#031525]/60 to-[#031525]/45" />

      <main className="relative z-10 max-w-6xl mx-auto space-y-8">
        <div className="grid grid-cols-2 sm:grid-cols-3 gap-4">
          <div className="glass-panel rounded-2xl p-4">
            <div className="text-xs text-slate-300">{t('dashAnalysed')}</div>
            <div className="font-heading text-2xl font-bold text-[#00E5B0] mt-1">
              {dashboardStats.total_analysed}
            </div>
          </div>
          <div className="glass-panel rounded-2xl p-4">
            <div className="text-xs text-slate-300">{t('dashUploaded')}</div>
            <div className="font-heading text-2xl font-bold text-[#00D9FF] mt-1">
              {dashboardStats.total_uploaded}
            </div>
          </div>
          <div className="glass-panel rounded-2xl p-4 col-span-2 sm:col-span-1 flex items-center justify-between gap-2">
            <div>
              <div className="text-xs text-slate-300">{t('dashStatusCard')}</div>
              <div className="font-heading text-base font-bold mt-1">
                {activeReport ? activeReport.report_category : 'Ready'}
              </div>
            </div>
            <button
              type="button"
              onClick={() => navigate('/upload')}
              className="px-3.5 py-2 rounded-xl bg-[#0066FF] text-white text-xs font-semibold hover:brightness-110 transition"
            >
              {t('btnUploadNow')}
            </button>
          </div>
        </div>

        {!activeReport ? (
          <div className="glass-panel rounded-2xl p-10 text-center space-y-4">
            <FileText className="w-10 h-10 mx-auto text-[#00D9FF]" />
            <h1 className="font-heading text-2xl font-bold">No Report Analysed Yet</h1>
            <p className="text-sm text-slate-300 max-w-md mx-auto">
              Upload your report directly from your computer to extract its actual contents, view clear explanations, and see dynamic visual charts.
            </p>
            <div className="pt-2">
              <button
                type="button"
                onClick={() => navigate('/upload')}
                className="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-[#0066FF] text-white text-sm font-semibold hover:brightness-110 transition"
              >
                <Upload className="w-4 h-4" />
                <span>{t('btnUploadNow')}</span>
              </button>
            </div>
          </div>
        ) : (
          <>
            <ReportAnalysisView onUploadAnother={handleUploadAnother} />
            <section className="space-y-4">
              <div>
                <h2 className="font-heading text-2xl font-bold">{t('graphicsTitle')}</h2>
                <p className="text-sm text-slate-300 mt-1">{t('graphicsSub')}</p>
              </div>
              <GraphicalAnalysisSection />
            </section>
          </>
        )}

        <footer className="text-xs text-slate-300 text-center">
          {t('disclaimer')}
        </footer>
      </main>
    </div>
  );
};
