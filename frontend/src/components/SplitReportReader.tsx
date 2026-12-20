import React, { useMemo, useState } from 'react';
import {
  ZoomIn,
  ZoomOut,
  ChevronLeft,
  ChevronRight,
  Search,
  Copy,
  Check,
  Volume2,
  Edit3,
  Save,
  AlertTriangle,
} from 'lucide-react';
import { useApp } from '../hooks/AppContext';
import { api, LabResult, resolveBackendUrl } from '../services/api';

interface SplitReportReaderProps {
  initialPage?: number;
  onListenText?: (text: string) => void;
}

export const SplitReportReader: React.FC<SplitReportReaderProps> = ({
  initialPage = 1,
  onListenText,
}) => {
  const { activeReport, activeSummary, loadReport } = useApp();
  const [currentPage, setCurrentPage] = useState(initialPage);
  const [zoom, setZoom] = useState(1);
  const [searchQuery, setSearchQuery] = useState('');
  const [highlightedTerm, setHighlightedTerm] = useState<string | null>(null);
  const [copiedId, setCopiedId] = useState<string | null>(null);
  const [editingResult, setEditingResult] = useState<LabResult | null>(null);
  const [editVal, setEditVal] = useState('');
  const [editUnit, setEditUnit] = useState('');
  const [editRef, setEditRef] = useState('');
  const [savingEdit, setSavingEdit] = useState(false);

  React.useEffect(() => {
    setCurrentPage(initialPage);
  }, [initialPage]);

  const pageObj = useMemo(() => {
    if (!activeReport) return null;
    return activeReport.pages.find((p) => p.page_number === currentPage) || activeReport.pages[0] || null;
  }, [activeReport, currentPage]);

  const [pageBlobUrl, setPageBlobUrl] = useState<string | null>(null);

  React.useEffect(() => {
    let active = true;
    let created: string | null = null;
    if (!pageObj?.image_url) {
      setPageBlobUrl(null);
      return;
    }
    api
      .fetchBlobUrl(pageObj.image_url)
      .then((u) => {
        if (!active) {
          URL.revokeObjectURL(u);
          return;
        }
        created = u;
        setPageBlobUrl(u);
      })
      .catch(() => {
        if (active) setPageBlobUrl(null);
      });
    return () => {
      active = false;
      if (created) URL.revokeObjectURL(created);
    };
  }, [pageObj?.image_url]);

  if (!activeReport || !activeSummary) {
    return (
      <div className="p-8 text-center text-sm text-[#627D98]">
        Load or upload a medical report to open the Original vs Simple split viewer.
      </div>
    );
  }

  const termsToShow = (activeSummary.localized_terms || activeReport.terms || []).filter((t) => {
    if (!searchQuery.trim()) return true;
    const q = searchQuery.toLowerCase();
    return (
      t.term.toLowerCase().includes(q) ||
      t.simple_meaning.toLowerCase().includes(q) ||
      (t.full_form || '').toLowerCase().includes(q)
    );
  });

  const handleCopy = (id: string, text: string) => {
    navigator.clipboard.writeText(text);
    setCopiedId(id);
    setTimeout(() => setCopiedId(null), 1500);
  };

  const openEdit = (r: LabResult) => {
    setEditingResult(r);
    setEditVal(r.value_raw);
    setEditUnit(r.unit || '');
    setEditRef(r.ref_range_raw || '');
  };

  const submitCorrection = async () => {
    if (!editingResult) return;
    setSavingEdit(true);
    try {
      await api.applyCorrections(activeReport.id, [
        { id: editingResult.id, value_raw: editVal, unit: editUnit, ref_range_raw: editRef },
      ]);
      await loadReport(activeReport.id);
      setEditingResult(null);
    } finally {
      setSavingEdit(false);
    }
  };

  // Highlight matching bounding boxes on the rendered page image
  const matchingLines = (pageObj?.lines || []).filter((ln) => {
    if (!highlightedTerm && !searchQuery.trim()) return false;
    const needle = (highlightedTerm || searchQuery).toLowerCase();
    return ln.text.toLowerCase().includes(needle);
  });

  return (
    <div className="space-y-4">
      {/* Synchronized Control Bar */}
      <div className="flex flex-wrap items-center justify-between gap-3 p-3 rounded-2xl bg-white dark:bg-[#071E34] border border-slate-200 dark:border-cyan/20">
        <div className="flex items-center gap-2">
          <button
            onClick={() => setCurrentPage((p) => Math.max(1, p - 1))}
            disabled={currentPage <= 1}
            className="p-1.5 rounded-lg border border-slate-200 dark:border-white/15 disabled:opacity-40"
            aria-label="Previous Page"
          >
            <ChevronLeft className="w-4 h-4" />
          </button>
          <span className="text-xs font-semibold px-2">
            Page {currentPage} / {activeReport.page_count}
          </span>
          <button
            onClick={() => setCurrentPage((p) => Math.min(activeReport.page_count, p + 1))}
            disabled={currentPage >= activeReport.page_count}
            className="p-1.5 rounded-lg border border-slate-200 dark:border-white/15 disabled:opacity-40"
            aria-label="Next Page"
          >
            <ChevronRight className="w-4 h-4" />
          </button>
          <div className="h-5 w-px bg-slate-200 dark:bg-white/15 mx-1" />
          <button
            onClick={() => setZoom((z) => Math.max(0.6, +(z - 0.15).toFixed(2)))}
            className="p-1.5 rounded-lg border border-slate-200 dark:border-white/15"
            aria-label="Zoom Out"
          >
            <ZoomOut className="w-4 h-4" />
          </button>
          <span className="text-xs font-mono w-12 text-center">{Math.round(zoom * 100)}%</span>
          <button
            onClick={() => setZoom((z) => Math.min(2.2, +(z + 0.15).toFixed(2)))}
            className="p-1.5 rounded-lg border border-slate-200 dark:border-white/15"
            aria-label="Zoom In"
          >
            <ZoomIn className="w-4 h-4" />
          </button>
        </div>

        <div className="flex flex-wrap items-center gap-2">
          <div className="relative">
            <Search className="w-3.5 h-3.5 absolute left-2.5 top-1/2 -translate-y-1/2 text-slate-400" />
            <input
              type="text"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              placeholder="Search term or finding..."
              className="pl-8 pr-3 py-1.5 text-xs rounded-lg border border-slate-200 dark:border-white/15 bg-slate-50 dark:bg-white/5 focus:outline-none focus:border-[#0066FF]"
            />
          </div>
        </div>
      </div>

      {/* Split Screen Panels */}
      <div className="grid lg:grid-cols-2 gap-5">
        {/* LEFT PANEL: Original PDF/Image Page + Interactive Highlight Overlay */}
        <div className="bg-white dark:bg-[#071E34] rounded-2xl border border-slate-200 dark:border-cyan/20 overflow-hidden flex flex-col">
          <div className="px-4 py-2.5 border-b border-slate-200 dark:border-white/10 flex items-center justify-between bg-slate-50 dark:bg-white/5">
            <span className="text-xs font-bold uppercase tracking-wider text-[#102A43] dark:text-cyan">
              Original Document (Page {currentPage})
            </span>
            <span className="text-[11px] text-[#627D98] dark:text-slate-400">
              {pageObj?.used_ocr ? `OCR Confidence: ${pageObj.avg_confidence}%` : 'Digital Text Layer'}
            </span>
          </div>
          <div className="p-4 overflow-auto max-h-[650px] bg-slate-100 dark:bg-[#031525]">
            {pageObj && pageBlobUrl ? (
              <div
                className="relative mx-auto shadow-lg bg-white origin-top-left"
                style={{ width: `${zoom * 100}%`, maxWidth: 'none' }}
              >
                <img
                  src={pageBlobUrl}
                  alt={`Report Page ${currentPage}`}
                  className="w-full h-auto block select-none"
                />
                {/* Bounding-box highlights on original image */}
                {matchingLines.map(
                  (ln, idx) =>
                    ln.bbox &&
                    pageObj.width > 0 &&
                    pageObj.height > 0 && (
                      <div
                        key={idx}
                        title={ln.text}
                        style={{
                          left: `${(ln.bbox[0] / pageObj.width) * 100}%`,
                          top: `${(ln.bbox[1] / pageObj.height) * 100}%`,
                          width: `${(ln.bbox[2] / pageObj.width) * 100}%`,
                          height: `${(ln.bbox[3] / pageObj.height) * 100}%`,
                        }}
                        className="absolute bg-[#00D9FF]/25 border-2 border-[#0077FF] rounded pointer-events-none"
                      />
                    )
                )}
              </div>
            ) : pageObj ? (
              <pre className="p-4 rounded-xl bg-white dark:bg-[#071E34] border border-slate-200 dark:border-white/10 text-xs font-mono whitespace-pre-wrap leading-relaxed overflow-auto">
                {pageObj.text || 'No text content on this section.'}
              </pre>
            ) : null}

            {/* Clickable Extracted Terms Strip on Original Text */}
            {activeReport.terms.length > 0 && (
              <div className="mt-4 p-3 rounded-xl bg-white dark:bg-[#071E34] border border-slate-200 dark:border-white/10">
                <div className="text-[11px] font-semibold text-[#627D98] mb-2">
                  Click any detected medical term in this document to highlight its explanation:
                </div>
                <div className="flex flex-wrap gap-1.5">
                  {activeReport.terms.map((t) => (
                    <button
                      key={t.id}
                      onClick={() => {
                        setHighlightedTerm(t.term);
                        setCurrentPage(t.page_number);
                      }}
                      className={`px-2 py-1 rounded-md text-xs font-medium transition ${
                        highlightedTerm === t.term
                          ? 'bg-[#0066FF] text-white'
                          : 'bg-blue-50 dark:bg-cyan/10 text-[#0066FF] dark:text-cyan hover:bg-blue-100'
                      }`}
                    >
                      {t.term}
                    </button>
                  ))}
                </div>
              </div>
            )}
          </div>
        </div>

        {/* RIGHT PANEL: Simplified Explanation + Verification Controls */}
        <div className="bg-white dark:bg-[#071E34] rounded-2xl border border-slate-200 dark:border-cyan/20 overflow-hidden flex flex-col">
          <div className="px-4 py-2.5 border-b border-slate-200 dark:border-white/10 flex items-center justify-between bg-blue-50/60 dark:bg-cyan/10">
            <span className="text-xs font-bold uppercase tracking-wider text-[#0066FF] dark:text-cyan">
              Simplified Explanation (English)
            </span>
            <div className="flex items-center gap-2">
              <span className="text-[11px] px-2 py-0.5 rounded-full bg-white dark:bg-[#031525] border border-slate-200 dark:border-cyan/20">
                {activeSummary.mode_label}
              </span>
              {onListenText && (
                <button
                  onClick={() =>
                    onListenText(`${activeSummary.overview} ${activeSummary.conclusion_explanation}`)
                  }
                  className="p-1.5 rounded-lg bg-[#0066FF] text-white hover:brightness-110"
                  title="Listen to summary"
                >
                  <Volume2 className="w-3.5 h-3.5" />
                </button>
              )}
            </div>
          </div>

          <div className="p-4 space-y-4 overflow-y-auto max-h-[650px]">
            {activeSummary.translation_limitation && (
              <div className="p-2.5 rounded-lg bg-amber-50 dark:bg-amber-900/20 border border-amber-200 dark:border-amber-700/40 text-xs text-amber-800 dark:text-amber-200">
                {activeSummary.translation_limitation}
              </div>
            )}

            {/* Overview */}
            <div className="p-4 rounded-xl bg-slate-50 dark:bg-white/5 border border-slate-200 dark:border-white/10">
              <div className="flex items-center justify-between mb-1.5">
                <h4 className="font-heading font-bold text-sm text-[#102A43] dark:text-white">Overview</h4>
                <button
                  onClick={() => handleCopy('overview', activeSummary.overview)}
                  className="text-xs text-[#627D98] hover:text-[#0066FF] flex items-center gap-1"
                >
                  {copiedId === 'overview' ? <Check className="w-3.5 h-3.5 text-emerald-600" /> : <Copy className="w-3.5 h-3.5" />}
                  <span>Copy</span>
                </button>
              </div>
              <p className="text-sm leading-relaxed text-[#102A43] dark:text-slate-200">{activeSummary.overview}</p>
            </div>

            {/* Conclusion */}
            <div className="p-4 rounded-xl bg-blue-50/70 dark:bg-cyan/10 border border-blue-200 dark:border-cyan/25">
              <h4 className="font-heading font-bold text-sm text-[#0066FF] dark:text-cyan mb-1.5">
                Report Conclusion / Impression
              </h4>
              <p className="text-sm leading-relaxed text-[#102A43] dark:text-slate-100">
                {activeSummary.conclusion_explanation}
              </p>
            </div>

            {/* Extracted Values with Inline OCR Correction */}
            {activeReport.results.length > 0 && (
              <div>
                <h4 className="font-heading font-bold text-sm mb-2">Extracted Values (Click Edit to Correct OCR)</h4>
                <div className="space-y-2">
                  {activeReport.results.map((r) => (
                    <div
                      key={r.id}
                      onClick={() => {
                        setCurrentPage(r.page_number);
                        setHighlightedTerm(r.test_name);
                      }}
                      className={`p-3 rounded-xl border cursor-pointer transition ${
                        highlightedTerm === r.test_name
                          ? 'border-[#0066FF] bg-blue-50/50 dark:bg-cyan/15'
                          : 'border-slate-200 dark:border-white/10 hover:border-blue-300'
                      }`}
                    >
                      <div className="flex items-center justify-between gap-2">
                        <div className="flex items-center gap-2">
                          <span className="font-semibold text-sm">{r.test_name}</span>
                          {r.needs_verification && (
                            <span className="inline-flex items-center gap-1 px-1.5 py-0.5 rounded bg-amber-100 text-amber-800 text-[10px] font-bold">
                              <AlertTriangle className="w-3 h-3" /> Verify OCR
                            </span>
                          )}
                        </div>
                        <div className="flex items-center gap-2">
                          <span className="font-bold text-sm">
                            {r.value_raw} {r.unit || ''}
                          </span>
                          <button
                            onClick={(e) => {
                              e.stopPropagation();
                              openEdit(r);
                            }}
                            className="p-1 rounded hover:bg-slate-200 dark:hover:bg-white/10 text-slate-500"
                            title="Correct extracted value"
                          >
                            <Edit3 className="w-3.5 h-3.5" />
                          </button>
                        </div>
                      </div>
                      <div className="text-xs text-[#627D98] dark:text-slate-300 mt-1 flex justify-between">
                        <span>Range: {r.ref_range_raw || 'Unavailable'}</span>
                        <span>Page {r.page_number}</span>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* Term Explanations (Click to sync page) */}
            <div>
              <h4 className="font-heading font-bold text-sm mb-2">Medical Terms Explained ({termsToShow.length})</h4>
              <div className="space-y-2.5">
                {termsToShow.map((t) => (
                  <div
                    key={t.id}
                    onClick={() => {
                      setCurrentPage(t.page_number);
                      setHighlightedTerm(t.term);
                    }}
                    className={`p-3.5 rounded-xl border cursor-pointer transition ${
                      highlightedTerm === t.term
                        ? 'border-[#0066FF] bg-blue-50/70 dark:bg-cyan/15 shadow-sm'
                        : 'border-slate-200 dark:border-white/10 hover:border-blue-300'
                    }`}
                  >
                    <div className="flex items-center justify-between gap-2 mb-1">
                      <span className="font-bold text-sm text-[#102A43] dark:text-white">{t.term}</span>
                      <div className="flex items-center gap-2">
                        <span className="text-[11px] px-2 py-0.5 rounded bg-slate-100 dark:bg-white/10 text-[#627D98] dark:text-slate-300">
                          Page {t.page_number}
                        </span>
                        {onListenText && (
                          <button
                            onClick={(e) => {
                              e.stopPropagation();
                              onListenText(`${t.term}. ${t.simple_meaning}`);
                            }}
                            className="p-1 rounded hover:bg-blue-100 text-[#0066FF]"
                            aria-label={`Listen to ${t.term}`}
                          >
                            <Volume2 className="w-3.5 h-3.5" />
                          </button>
                        )}
                      </div>
                    </div>
                    <p className="text-xs text-[#102A43] dark:text-slate-200 leading-relaxed">{t.simple_meaning}</p>
                    {t.negation_preserved && t.negation_context && (
                      <div className="mt-1.5 text-[11px] px-2 py-1 rounded bg-emerald-50 dark:bg-emerald-900/25 text-emerald-700 dark:text-emerald-300">
                        Preserved Negation: &ldquo;{t.negation_context}&rdquo;
                      </div>
                    )}
                  </div>
                ))}
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Inline Correction Modal */}
      {editingResult && (
        <div className="fixed inset-0 z-50 bg-black/50 flex items-center justify-center p-4">
          <div className="bg-white dark:bg-[#071E34] rounded-2xl max-w-md w-full p-6 border border-slate-200 dark:border-cyan/25 shadow-2xl space-y-4">
            <h3 className="font-heading text-lg font-bold">Verify & Correct Extracted Value</h3>
            <p className="text-xs text-[#627D98]">
              Test: <b>{editingResult.test_name}</b> (Page {editingResult.page_number})
            </p>
            <div className="space-y-3">
              <div>
                <label className="block text-xs font-semibold mb-1">Result Value</label>
                <input
                  value={editVal}
                  onChange={(e) => setEditVal(e.target.value)}
                  className="w-full px-3 py-2 rounded-lg border border-slate-300 dark:border-white/20 bg-transparent text-sm"
                />
              </div>
              <div>
                <label className="block text-xs font-semibold mb-1">Unit</label>
                <input
                  value={editUnit}
                  onChange={(e) => setEditUnit(e.target.value)}
                  className="w-full px-3 py-2 rounded-lg border border-slate-300 dark:border-white/20 bg-transparent text-sm"
                />
              </div>
              <div>
                <label className="block text-xs font-semibold mb-1">Printed Reference Range</label>
                <input
                  value={editRef}
                  onChange={(e) => setEditRef(e.target.value)}
                  className="w-full px-3 py-2 rounded-lg border border-slate-300 dark:border-white/20 bg-transparent text-sm"
                />
              </div>
            </div>
            <div className="flex justify-end gap-2 pt-2">
              <button
                onClick={() => setEditingResult(null)}
                className="px-4 py-2 rounded-lg text-sm border border-slate-300 dark:border-white/20"
              >
                Cancel
              </button>
              <button
                onClick={submitCorrection}
                disabled={savingEdit}
                className="px-4 py-2 rounded-lg text-sm font-semibold bg-[#0066FF] text-white flex items-center gap-1.5"
              >
                <Save className="w-4 h-4" />
                <span>{savingEdit ? 'Recalculating...' : 'Save Correction'}</span>
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

