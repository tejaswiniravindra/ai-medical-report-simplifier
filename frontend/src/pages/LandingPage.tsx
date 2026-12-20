import React, { useEffect, useState } from 'react';
import {
  Upload,
  LayoutDashboard,
  FileCheck2,
  Files,
  Activity,
  BarChart3,
  Clock,
  Trash2,
  FolderOpen,
  Download,
  ArrowUp,
  Sparkles,
  FileText,
  Globe,
  ShieldCheck,
  CheckCircle2,
  ScanText,
  ArrowRight,
} from 'lucide-react';
import { Navbar } from '../components/Navbar';
import { ReportUploadBox } from '../components/ReportUploadBox';
import { ReportAnalysisView } from '../components/ReportAnalysisView';
import { GraphicalAnalysisSection } from '../components/GraphicalAnalysisSection';
import { useApp } from '../hooks/AppContext';
import { api } from '../services/api';

export const LandingPage: React.FC = () => {
  const {
    activeReport,
    userHistory,
    dashboardStats,
    loadReport,
    deleteHistoryReport,
    clearActiveReport,
    language,
    user,
    t,
  } = useApp();

  const [showTopBtn, setShowTopBtn] = useState(false);

  useEffect(() => {
    const onScroll = () => {
      setShowTopBtn(window.scrollY > 360);
    };
    window.addEventListener('scroll', onScroll, { passive: true });
    return () => window.removeEventListener('scroll', onScroll);
  }, []);

  const scrollToSection = (id: string) => {
    document.getElementById(id)?.scrollIntoView({ behavior: 'smooth', block: 'start' });
  };

  const handleReportAnalysed = () => {
    setTimeout(() => {
      scrollToSection('analysis');
    }, 150);
  };

  const handleOpenRecent = async (reportId: string) => {
    await loadReport(reportId);
    scrollToSection('analysis');
  };

  const statusBadgeText =
    dashboardStats.processing_count > 0
      ? 'Processing'
      : activeReport?.status === 'completed'
      ? 'Completed'
      : dashboardStats.error_count > 0 && dashboardStats.total_analysed === 0
      ? 'Needs Review'
      : dashboardStats.total_analysed > 0
      ? 'Ready'
      : 'Waiting for Upload';

  return (
    <div className="relative bg-[#031525] text-[#F5FAFF] min-h-screen overflow-x-hidden">
      <Navbar isLanding />

      {/* Preserved 3D Animated Background Video (Untouched) */}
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

      <main className="relative z-10 pt-20 pb-20 px-4 sm:px-8 max-w-6xl mx-auto space-y-20">
        {/* 1. HOME / WELCOME SECTION */}
        <section id="home" className="min-h-[82vh] flex items-center py-10 scroll-mt-20">
          <div className="max-w-2xl space-y-6">
            <div className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full glass-panel text-xs font-semibold text-[#00D9FF]">
              <Sparkles className="w-3.5 h-3.5" />
              <span>AMRS • {t('tagline')}</span>
            </div>

            <h1 className="font-heading text-4xl sm:text-5xl lg:text-6xl font-bold leading-[1.1] tracking-tight text-[#F5FAFF]">
              {t('heroHeadline1')}{' '}
              <span className="text-transparent bg-clip-text bg-gradient-to-r from-[#00D9FF] to-[#00E5B0]">
                {t('heroHeadline2')}
              </span>{' '}
              {t('heroHeadline3')}
            </h1>

            <p className="text-base sm:text-lg text-slate-200 leading-relaxed max-w-xl">
              {t('heroSub')}
            </p>

            <div className="flex flex-wrap gap-3 pt-1">
              <button
                type="button"
                onClick={() => scrollToSection('upload')}
                className="inline-flex items-center gap-2 px-6 py-3.5 rounded-xl font-semibold text-sm bg-gradient-to-r from-[#0077FF] to-[#00D9FF] text-white shadow-lg shadow-[#0077FF]/30 hover:brightness-110 transition"
              >
                <Upload className="w-4 h-4" />
                <span>{t('btnUploadNow')}</span>
              </button>
              <button
                type="button"
                onClick={() => scrollToSection('dashboard')}
                className="inline-flex items-center gap-2 px-5 py-3.5 rounded-xl font-semibold text-sm glass-panel text-[#F5FAFF] hover:border-[#00D9FF] transition"
              >
                <LayoutDashboard className="w-4 h-4 text-[#00D9FF]" />
                <span>{t('btnOpenDashboard')}</span>
              </button>
            </div>

            <div className="grid grid-cols-2 sm:grid-cols-4 gap-2.5 pt-2">
              {[
                { icon: ScanText, label: 'PDF & Image OCR' },
                { icon: Globe, label: '4 Audio Languages' },
                { icon: BarChart3, label: 'Dynamic Charts' },
                { icon: ShieldCheck, label: 'Privacy First' },
              ].map((badge) => (
                <div
                  key={badge.label}
                  className="flex items-center gap-2 px-3 py-2 rounded-xl glass-panel text-xs text-slate-200"
                >
                  <badge.icon className="w-3.5 h-3.5 text-[#00D9FF] shrink-0" />
                  <span>{badge.label}</span>
                </div>
              ))}
            </div>
          </div>
        </section>

        {/* 2. PROFESSIONAL DASHBOARD SECTION (Live Real Stats Only) */}
        <section id="dashboard" className="scroll-mt-24 space-y-6">
          <div className="glass-panel rounded-3xl p-6 sm:p-8 space-y-6">
            <div className="flex flex-wrap items-center justify-between gap-4">
              <div>
                <h2 className="font-heading text-2xl sm:text-3xl font-bold text-[#F5FAFF]">
                  {user ? `Welcome, ${user.full_name}` : t('dashWelcome')}
                </h2>
                <p className="text-sm text-slate-300 mt-1">{t('dashSub')}</p>
              </div>
              <div className="flex flex-wrap gap-2.5">
                <button
                  type="button"
                  onClick={() => scrollToSection('upload')}
                  className="inline-flex items-center gap-2 px-4 py-2.5 rounded-xl bg-[#0066FF] text-white text-xs font-semibold hover:brightness-110 transition"
                >
                  <Upload className="w-3.5 h-3.5" />
                  <span>{t('btnUploadNow')}</span>
                </button>
                {dashboardStats.latest_report_id && (
                  <button
                    type="button"
                    onClick={() => handleOpenRecent(dashboardStats.latest_report_id!)}
                    className="inline-flex items-center gap-2 px-4 py-2.5 rounded-xl border border-[#00D9FF]/40 text-[#00D9FF] text-xs font-semibold hover:bg-[#00D9FF]/10 transition"
                  >
                    <FolderOpen className="w-3.5 h-3.5" />
                    <span>{t('dashQuickAccess')}</span>
                  </button>
                )}
              </div>
            </div>

            {/* Real Metrics Grid */}
            <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
              <div className="rounded-2xl bg-white/[0.04] border border-white/10 p-4 space-y-1.5 hover:border-[#00D9FF]/40 transition">
                <div className="flex items-center justify-between text-xs text-slate-300">
                  <span>{t('dashAnalysed')}</span>
                  <FileCheck2 className="w-4 h-4 text-[#00E5B0]" />
                </div>
                <div className="font-heading text-3xl font-bold text-[#00E5B0]" data-testid="stat-total-analysed">
                  {dashboardStats.total_analysed}
                </div>
                <div className="text-[11px] text-slate-400">Completed user analyses</div>
              </div>

              <div className="rounded-2xl bg-white/[0.04] border border-white/10 p-4 space-y-1.5 hover:border-[#00D9FF]/40 transition">
                <div className="flex items-center justify-between text-xs text-slate-300">
                  <span>{t('dashUploaded')}</span>
                  <Files className="w-4 h-4 text-[#00D9FF]" />
                </div>
                <div className="font-heading text-3xl font-bold text-[#00D9FF]" data-testid="stat-total-uploaded">
                  {dashboardStats.total_uploaded}
                </div>
                <div className="text-[11px] text-slate-400">Real user files stored</div>
              </div>

              <div className="rounded-2xl bg-white/[0.04] border border-white/10 p-4 space-y-1.5 hover:border-[#00D9FF]/40 transition">
                <div className="flex items-center justify-between text-xs text-slate-300">
                  <span>{t('dashOverviewCard')}</span>
                  <BarChart3 className="w-4 h-4 text-blue-400" />
                </div>
                <div className="font-heading text-lg font-bold text-[#F5FAFF] truncate">
                  {activeReport
                    ? activeReport.results.length > 0
                      ? `${activeReport.results.length} Parameters`
                      : `${activeReport.page_count} Page(s)`
                    : 'No Active Report'}
                </div>
                <div className="text-[11px] text-slate-400 truncate">
                  {activeReport ? activeReport.display_name : 'Upload a file to inspect'}
                </div>
              </div>

              <div className="rounded-2xl bg-white/[0.04] border border-white/10 p-4 space-y-1.5 hover:border-[#00D9FF]/40 transition">
                <div className="flex items-center justify-between text-xs text-slate-300">
                  <span>{t('dashStatusCard')}</span>
                  <Activity className="w-4 h-4 text-amber-400" />
                </div>
                <div className="font-heading text-xl font-bold text-[#F5FAFF]">{statusBadgeText}</div>
                <div className="text-[11px] text-slate-400">Real-time extraction pipeline</div>
              </div>
            </div>

            {/* Recently Analysed Reports Strip */}
            <div className="pt-2 border-t border-white/10">
              <div className="flex items-center justify-between mb-3">
                <h3 className="text-sm font-bold text-[#F5FAFF]">{t('dashRecentTitle')}</h3>
                {userHistory.length > 0 && (
                  <button
                    type="button"
                    onClick={() => scrollToSection('recent')}
                    className="text-xs text-[#00D9FF] hover:underline flex items-center gap-1"
                  >
                    <span>View All ({userHistory.length})</span>
                    <ArrowRight className="w-3 h-3" />
                  </button>
                )}
              </div>

              {userHistory.length === 0 ? (
                <div className="text-xs text-slate-300 bg-white/[0.03] border border-white/10 rounded-xl p-4">
                  {t('recentEmpty')}
                </div>
              ) : (
                <div className="grid sm:grid-cols-3 gap-3">
                  {userHistory.slice(0, 3).map((rep) => (
                    <button
                      key={rep.id}
                      type="button"
                      onClick={() => handleOpenRecent(rep.id)}
                      className="text-left p-3.5 rounded-xl bg-white/[0.04] border border-white/10 hover:border-[#00D9FF] transition space-y-1"
                    >
                      <div className="font-semibold text-sm text-[#F5FAFF] truncate">{rep.display_name}</div>
                      <div className="text-[11px] text-slate-300 flex items-center justify-between">
                        <span>{rep.report_category || rep.file_type.toUpperCase()}</span>
                        <span className="text-[#00E5B0] capitalize">{rep.status}</span>
                      </div>
                    </button>
                  ))}
                </div>
              )}
            </div>
          </div>
        </section>

        {/* 3. DEDICATED REPORT UPLOAD SECTION */}
        <section id="upload" className="scroll-mt-24 space-y-4">
          <div>
            <h2 className="font-heading text-2xl sm:text-3xl font-bold text-[#F5FAFF]">
              {t('uploadTitle')}
            </h2>
            <p className="text-sm text-slate-300 mt-1">{t('uploadSub')}</p>
          </div>
          <ReportUploadBox variant="dark" onAnalysed={handleReportAnalysed} />
        </section>

        {/* 4. ADVANCED REPORT ANALYSIS SECTION (7 Structured Subsections) */}
        <section id="analysis" className="scroll-mt-24 space-y-4">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <div>
              <h2 className="font-heading text-2xl sm:text-3xl font-bold text-[#F5FAFF]">
                {t('navAnalysis')}
              </h2>
              <p className="text-sm text-slate-300 mt-1">
                Structured breakdown generated directly from your uploaded document.
              </p>
            </div>
          </div>

          {activeReport ? (
            <ReportAnalysisView
              onUploadAnother={() => {
                clearActiveReport();
                scrollToSection('upload');
              }}
            />
          ) : (
            <div className="glass-panel rounded-2xl p-8 text-center space-y-3">
              <FileText className="w-9 h-9 mx-auto text-[#00D9FF] opacity-85" />
              <h3 className="font-heading text-lg font-bold text-[#F5FAFF]">No Active Report Selected</h3>
              <p className="text-sm text-slate-300 max-w-md mx-auto">
                Upload a PDF or image report above, or select one of your previously uploaded reports from Recent Reports below.
              </p>
              <button
                type="button"
                onClick={() => scrollToSection('upload')}
                className="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-[#0066FF] text-white text-xs font-semibold hover:brightness-110 transition"
              >
                <Upload className="w-3.5 h-3.5" />
                <span>{t('btnUploadNow')}</span>
              </button>
            </div>
          )}
        </section>

        {/* 5. GRAPHICAL REPRESENTATION OF ANALYSIS */}
        <section id="graphics" className="scroll-mt-24 space-y-4">
          <div>
            <h2 className="font-heading text-2xl sm:text-3xl font-bold text-[#F5FAFF]">
              {t('graphicsTitle')}
            </h2>
            <p className="text-sm text-slate-300 mt-1">{t('graphicsSub')}</p>
          </div>
          <GraphicalAnalysisSection />
        </section>

        {/* 6. RECENT REPORTS & HISTORY */}
        <section id="recent" className="scroll-mt-24 space-y-4">
          <div>
            <h2 className="font-heading text-2xl sm:text-3xl font-bold text-[#F5FAFF]">
              {t('recentTitle')}
            </h2>
            <p className="text-sm text-slate-300 mt-1">{t('recentSub')}</p>
          </div>

          <div className="glass-panel rounded-2xl p-5 sm:p-6">
            {userHistory.length === 0 ? (
              <div className="py-8 text-center text-sm text-slate-300">
                <Clock className="w-8 h-8 mx-auto text-[#00D9FF]/70 mb-2" />
                <p>{t('recentEmpty')}</p>
              </div>
            ) : (
              <div className="space-y-3">
                {userHistory.map((rep) => (
                  <div
                    key={rep.id}
                    className="rounded-xl bg-white/[0.04] border border-white/10 p-4 flex flex-wrap items-center justify-between gap-3 hover:border-[#00D9FF]/35 transition"
                  >
                    <div className="min-w-0 flex-1">
                      <div className="font-semibold text-sm text-[#F5FAFF] truncate">
                        {rep.display_name}
                      </div>
                      <div className="text-xs text-slate-300 mt-0.5 flex flex-wrap gap-2">
                        <span>{rep.report_category || rep.file_type.toUpperCase()}</span>
                        <span>• {new Date(rep.created_at).toLocaleString()}</span>
                        <span>• {rep.page_count} page(s)</span>
                        <span
                          className={`px-2 py-0.5 rounded-full text-[11px] font-semibold ${
                            rep.status === 'completed'
                              ? 'bg-emerald-500/20 text-emerald-300'
                              : rep.status === 'error'
                              ? 'bg-red-500/20 text-red-300'
                              : 'bg-amber-500/20 text-amber-300'
                          }`}
                        >
                          {rep.status}
                        </span>
                      </div>
                    </div>

                    <div className="flex items-center gap-2">
                      {rep.status === 'completed' && (
                        <>
                          <button
                            type="button"
                            onClick={() => handleOpenRecent(rep.id)}
                            className="px-3 py-1.5 rounded-lg bg-[#0066FF] text-white text-xs font-semibold flex items-center gap-1.5 hover:brightness-110"
                          >
                            <FolderOpen className="w-3.5 h-3.5" />
                            <span>Open</span>
                          </button>
                          <button
                            type="button"
                            onClick={() => api.downloadFile(rep.id, 'pdf', language, rep.display_name).catch(() => {})}
                            className="p-2 rounded-lg border border-white/20 text-slate-200 hover:bg-white/10"
                            title="Download PDF"
                          >
                            <Download className="w-3.5 h-3.5" />
                          </button>
                        </>
                      )}
                      <button
                        type="button"
                        onClick={() => deleteHistoryReport(rep.id)}
                        className="p-2 rounded-lg border border-red-400/35 text-red-300 hover:bg-red-500/15"
                        title="Delete report"
                      >
                        <Trash2 className="w-3.5 h-3.5" />
                      </button>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>
        </section>

        {/* 7. ABOUT / HOW IT WORKS */}
        <section id="how-it-works" className="scroll-mt-24 space-y-5">
          <div>
            <h2 className="font-heading text-2xl sm:text-3xl font-bold text-[#F5FAFF]">
              {t('howTitle')}
            </h2>
            <p className="text-sm text-slate-300 mt-1">{t('howSub')}</p>
          </div>

          <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-4">
            {[
              {
                step: '01',
                title: 'Upload Real File',
                desc: 'Select PDF, JPG, JPEG, PNG, or document files directly from your computer.',
              },
              {
                step: '02',
                title: 'Extract Content & OCR',
                desc: 'PyMuPDF, table parsing, and OpenCV + Tesseract OCR read text, ranges, and numbers.',
              },
              {
                step: '03',
                title: 'Analyse & Visualise',
                desc: 'Values are compared against printed reference ranges and plotted on dynamic charts.',
              },
              {
                step: '04',
                title: '12-Language Output',
                desc: 'Read English explanations and listen in English, Kannada, Hindi, or Telugu.',
              },
            ].map((item) => (
              <div key={item.step} className="glass-panel rounded-2xl p-5 space-y-2 hover:border-[#00D9FF]/45 transition">
                <div className="flex items-center justify-between">
                  <span className="text-xs font-mono font-bold text-[#00D9FF]">STEP {item.step}</span>
                  <CheckCircle2 className="w-4 h-4 text-[#00E5B0]" />
                </div>
                <h3 className="font-heading font-bold text-base text-[#F5FAFF]">{item.title}</h3>
                <p className="text-xs text-slate-300 leading-relaxed">{item.desc}</p>
              </div>
            ))}
          </div>
        </section>

        <footer className="pt-6 border-t border-white/10 text-xs text-slate-300">
          <p>{t('disclaimer')}</p>
        </footer>
      </main>

      {/* Scroll to Top Button */}
      {showTopBtn && (
        <button
          type="button"
          onClick={() => window.scrollTo({ top: 0, behavior: 'smooth' })}
          aria-label="Scroll to top"
          className="fixed bottom-6 right-6 z-40 p-3 rounded-full bg-[#0077FF] text-white shadow-xl border border-[#00D9FF]/40 hover:brightness-110 transition"
        >
          <ArrowUp className="w-5 h-5" />
        </button>
      )}
    </div>
  );
};
