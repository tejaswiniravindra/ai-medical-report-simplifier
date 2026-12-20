import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { History as HistoryIcon, Search, Trash2, Edit2, Download, FolderOpen, Bookmark } from 'lucide-react';
import { Navbar } from '../components/Navbar';
import { api } from '../services/api';
import { useApp } from '../hooks/AppContext';

export const HistoryModule: React.FC<{ embedded?: boolean }> = ({ embedded = false }) => {
  const navigate = useNavigate();
  const { loadReport, language, clearActiveReport, activeReportId } = useApp();
  const [reports, setReports] = useState<any[]>([]);
  const [search, setSearch] = useState('');
  const [renamingId, setRenamingId] = useState<string | null>(null);
  const [renameVal, setRenameVal] = useState('');

  const fetchHistory = () => {
    api.getHistory(search, true).then((d) => setReports(d.reports || [])).catch(() => {});
  };

  useEffect(() => {
    fetchHistory();
  }, [search]);

  const openReport = async (id: string) => {
    await loadReport(id);
    navigate('/dashboard');
  };

  const handleDelete = async (id: string) => {
    await api.deleteHistoryItem(id);
    if (activeReportId === id) clearActiveReport();
    fetchHistory();
  };

  const handleClearAll = async () => {
    await api.clearHistory();
    clearActiveReport();
    fetchHistory();
  };

  const saveRename = async (id: string) => {
    if (!renameVal.trim()) return;
    await api.updateHistoryItem(id, { display_name: renameVal.trim() });
    setRenamingId(null);
    fetchHistory();
  };

  const toggleSave = async (rep: any) => {
    await api.updateHistoryItem(rep.id, { is_saved: !rep.is_saved });
    fetchHistory();
  };

  const content = (
    <div className="space-y-4">
      <div className="bg-white dark:bg-[#071E34] rounded-2xl border border-slate-200 dark:border-cyan/20 p-5 flex flex-wrap items-center justify-between gap-3">
        <div>
          <h2 className="font-heading text-xl font-bold flex items-center gap-2">
            <HistoryIcon className="w-5 h-5 text-[#0066FF] dark:text-cyan" />
            <span>Report History & Privacy Controls</span>
          </h2>
          <p className="text-xs text-[#627D98] dark:text-slate-400">
            Deleting any report permanently removes its uploaded files, rendered pages, and generated PDFs.
          </p>
        </div>
        <div className="flex flex-wrap items-center gap-2">
          <div className="relative">
            <Search className="w-4 h-4 absolute left-3 top-1/2 -translate-y-1/2 text-slate-400" />
            <input
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              placeholder="Search reports..."
              className="pl-9 pr-3 py-2 rounded-xl border border-slate-200 dark:border-white/15 bg-slate-50 dark:bg-white/5 text-sm"
            />
          </div>
          {reports.length > 0 && (
            <button
              onClick={handleClearAll}
              className="px-3.5 py-2 rounded-xl border border-red-300 text-red-600 text-xs font-semibold hover:bg-red-50"
            >
              Clear All History
            </button>
          )}
        </div>
      </div>

      {reports.length === 0 ? (
        <div className="p-8 bg-white dark:bg-[#071E34] rounded-2xl border border-slate-200 dark:border-cyan/20 text-center text-sm text-[#627D98]">
          No reports found in history.
        </div>
      ) : (
        <div className="space-y-3">
          {reports.map((rep) => (
            <div
              key={rep.id}
              className="bg-white dark:bg-[#071E34] rounded-2xl border border-slate-200 dark:border-cyan/20 p-4 flex flex-wrap items-center justify-between gap-3"
            >
              <div className="min-w-0 flex-1">
                {renamingId === rep.id ? (
                  <div className="flex items-center gap-2">
                    <input
                      value={renameVal}
                      onChange={(e) => setRenameVal(e.target.value)}
                      className="px-2.5 py-1 rounded-lg border border-blue-400 text-sm bg-transparent"
                    />
                    <button onClick={() => saveRename(rep.id)} className="px-2.5 py-1 rounded bg-[#0066FF] text-white text-xs">
                      Save
                    </button>
                  </div>
                ) : (
                  <div className="font-semibold text-sm truncate">{rep.display_name}</div>
                )}
                <div className="text-xs text-[#627D98] mt-0.5 flex flex-wrap gap-2">
                  <span>{rep.report_category || 'Medical Report'}</span>
                  <span>• {rep.page_count} page(s)</span>
                  <span>• {rep.test_count} test(s)</span>
                  <span>• {rep.is_saved ? 'Saved' : 'Temporary Session'}</span>
                </div>
              </div>

              <div className="flex items-center gap-1.5">
                <button
                  onClick={() => openReport(rep.id)}
                  className="px-3 py-1.5 rounded-lg bg-[#0066FF] text-white text-xs font-semibold flex items-center gap-1"
                >
                  <FolderOpen className="w-3.5 h-3.5" /> Open
                </button>
                <button
                  onClick={() => toggleSave(rep)}
                  className={`p-2 rounded-lg border ${
                    rep.is_saved ? 'border-emerald-300 text-emerald-600 bg-emerald-50' : 'border-slate-200 text-slate-500'
                  }`}
                  title={rep.is_saved ? 'Saved to History' : 'Save to History'}
                >
                  <Bookmark className="w-3.5 h-3.5" />
                </button>
                <button
                  onClick={() => {
                    setRenamingId(rep.id);
                    setRenameVal(rep.display_name);
                  }}
                  className="p-2 rounded-lg border border-slate-200 dark:border-white/15"
                  title="Rename"
                >
                  <Edit2 className="w-3.5 h-3.5" />
                </button>
                <button
                  type="button"
                  onClick={() => api.downloadFile(rep.id, 'pdf', language, rep.display_name).catch(() => {})}
                  className="p-2 rounded-lg border border-slate-200 dark:border-white/15"
                  title="Download PDF"
                >
                  <Download className="w-3.5 h-3.5" />
                </button>
                <button
                  onClick={() => handleDelete(rep.id)}
                  className="p-2 rounded-lg border border-red-200 text-red-600 hover:bg-red-50"
                  title="Delete Report Permanently"
                >
                  <Trash2 className="w-3.5 h-3.5" />
                </button>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );

  if (embedded) return content;

  return (
    <div className="min-h-screen bg-[#F4F8FC] dark:bg-[#031525] text-[#102A43] dark:text-[#F5FAFF] pt-20 pb-16 px-4 sm:px-6">
      <Navbar />
      <div className="max-w-5xl mx-auto">{content}</div>
    </div>
  );
};

