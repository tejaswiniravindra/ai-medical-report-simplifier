import React, { useMemo, useState } from 'react';
import {
  FileText,
  AlertOctagon,
  AlertTriangle,
  Download,
  Printer,
  Search,
  MessageSquare,
  Upload,
  ChevronDown,
  ChevronRight,
  Info,
  ShieldCheck,
} from 'lucide-react';
import { useApp } from '../hooks/AppContext';
import { api, LabResult } from '../services/api';
import { SplitReportReader } from './SplitReportReader';
import { ListenToReportPlayer } from './ListenToReportPlayer';
import { AskMyReport } from './AskMyReport';

const STATUS_BADGE: Record<string, string> = {
  GREEN: 'bg-emerald-50 text-emerald-800 border-emerald-200 dark:bg-emerald-900/30 dark:text-emerald-200 dark:border-emerald-700/40',
  AMBER: 'bg-amber-50 text-amber-800 border-amber-200 dark:bg-amber-900/30 dark:text-amber-200 dark:border-amber-700/40',
  RED: 'bg-red-50 text-red-800 border-red-200 dark:bg-red-900/30 dark:text-red-200 dark:border-red-700/40',
  GREY: 'bg-slate-100 text-slate-700 border-slate-200 dark:bg-white/10 dark:text-slate-300 dark:border-white/15',
  BLUE: 'bg-blue-50 text-blue-800 border-blue-200 dark:bg-blue-900/30 dark:text-blue-200 dark:border-blue-700/40',
};

interface ReportAnalysisViewProps {
  onUploadAnother: () => void;
}

export const ReportAnalysisView: React.FC<ReportAnalysisViewProps> = ({ onUploadAnother }) => {
  const {
    activeReport,
    activeSummary,
    sessionReports,
    loadReport,
    loadingReport,
    t,
  } = useApp();

  const [selectedResult, setSelectedResult] = useState<LabResult | null>(null);
  const [contentSearch, setContentSearch] = useState('');
  const [showOriginalCompare, setShowOriginalCompare] = useState(false);
  const [showAskPanel, setShowAskPanel] = useState(false);
  const [splitPage, setSplitPage] = useState(1);
  const [extractedOpen, setExtractedOpen] = useState(true);

  const comp = activeReport?.comprehensive_analysis;
  const results = activeReport?.results || [];
  const terms = activeReport?.terms || [];
  const tables = comp?.tables_analysis || [];
  const numericStats = comp?.statistical_analysis?.numeric_columns || [];

  const abnormalLabResults = useMemo(
    () => results.filter((r) => r.status_label === 'AMBER' || r.status_label === 'RED'),
    [results]
  );

  const realAnomalies = useMemo(() => {
    const raw = comp?.inconsistencies_and_anomalies || [];
    return raw.filter((item) => !item.toLowerCase().startsWith('no obvious numerical outliers'));
  }, [comp]);

  const filteredPages = useMemo(() => {
    const pgs = activeReport?.pages || [];
    if (!contentSearch.trim()) return pgs;
    const q = contentSearch.toLowerCase();
    return pgs.filter(
      (p) => (p.text || '').toLowerCase().includes(q) || (p.label || '').toLowerCase().includes(q)
    );
  }, [activeReport, contentSearch]);

  if (loadingReport) {
    return (
      <div className="bg-white dark:bg-[#071E34] text-[#102A43] dark:text-[#F5FAFF] rounded-2xl border border-slate-200 dark:border-cyan/20 p-10 text-center">
        <div className="inline-block w-7 h-7 border-2 border-[#0066FF] border-t-transparent rounded-full animate-spin mb-3" />
        <p className="text-sm font-semibold">Loading extracted report analysis...</p>
      </div>
    );
  }

  if (!activeReport || !activeSummary) return null;

  const isMedicalReport =
    results.length > 0 ||
    terms.length > 0 ||
    Boolean(activeReport.urgent_notices?.length) ||
    /blood|thyroid|liver|kidney|lipid|urine|ultrasound|mri|ct scan|x-ray|discharge|laboratory/i.test(
      activeReport.report_category || ''
    );

  const hasAbnormalSection =
    abnormalLabResults.length > 0 ||
    (activeReport.urgent_notices?.length || 0) > 0 ||
    realAnomalies.length > 0;

  const keyFindings = comp?.key_findings?.length ? comp.key_findings : activeSummary.key_findings || [];

  const hasExtractedPages = activeReport.pages && activeReport.pages.length > 0;
  const hasPageImages = activeReport.pages?.some((p) => Boolean(p.image_url));
  const usedOcrAny = activeReport.pages?.some((p) => p.used_ocr);

  let sectionCounter = 1;
  const numOverview = sectionCounter++;
  const numFindings = keyFindings.length > 0 ? sectionCounter++ : 0;
  const numExtracted = hasExtractedPages ? sectionCounter++ : 0;
  const numValues = results.length > 0 || tables.length > 0 ? sectionCounter++ : 0;
  const numAbnormal = hasAbnormalSection ? sectionCounter++ : 0;
  const numSimple = sectionCounter++;
  const numFinal = sectionCounter++;

  const entities = comp?.entities_and_references;
  const hasEntities = Boolean(
    entities &&
      (entities.dates?.length ||
        entities.named_entities?.length ||
        entities.monetary_values?.length ||
        entities.emails?.length)
  );

  const overviewText = comp?.executive_summary ? comp.executive_summary : activeSummary.overview;

  const conclusionText = comp?.final_conclusion
    ? comp.final_conclusion
    : activeSummary.conclusion_explanation;

  const hasTabularDownloads = results.length > 0 || tables.length > 0;

  return (
    <div className="bg-white dark:bg-[#071E34] text-[#102A43] dark:text-[#F5FAFF] rounded-2xl border border-slate-200 dark:border-cyan/20 shadow-sm overflow-hidden">
      {/* Document Header Bar */}
      <div className="px-6 py-5 border-b border-slate-200 dark:border-white/10 bg-slate-50/80 dark:bg-[#051B30] flex flex-wrap items-center justify-between gap-4">
        <div className="min-w-0">
          <div className="flex flex-wrap items-center gap-2.5">
            <FileText className="w-5 h-5 text-[#0066FF] dark:text-cyan shrink-0" />
            <h2 className="font-heading text-xl font-bold truncate max-w-md">
              {activeReport.display_name}
            </h2>
            {sessionReports.length > 1 && (
              <select
                value={activeReport.id}
                onChange={(e) => loadReport(e.target.value)}
                className="text-xs px-2.5 py-1 rounded-lg border border-slate-300 dark:border-white/20 bg-white dark:bg-[#031525]"
                aria-label="Switch uploaded file"
              >
                {sessionReports.map((sr) => (
                  <option key={sr.id} value={sr.id}>
                    {sr.display_name}
                  </option>
                ))}
              </select>
            )}
          </div>
          <p className="text-xs text-[#627D98] dark:text-slate-400 mt-1">
            {activeReport.report_category} • {activeReport.file_type.toUpperCase()} •{' '}
            {activeReport.page_count} page/section(s)
          </p>
        </div>

        <div className="flex flex-wrap items-center gap-2">
          <button
            type="button"
            onClick={() => setShowAskPanel((a) => !a)}
            className={`px-3 py-1.5 rounded-lg border text-xs font-semibold flex items-center gap-1.5 transition ${
              showAskPanel
                ? 'bg-[#0066FF] text-white border-[#0066FF]'
                : 'border-slate-300 dark:border-white/20 hover:bg-slate-100 dark:hover:bg-white/10'
            }`}
          >
            <MessageSquare className="w-3.5 h-3.5" />
            <span>Ask Question</span>
          </button>

          <button
            type="button"
            onClick={onUploadAnother}
            className="px-3.5 py-1.5 rounded-lg bg-[#0066FF] text-white text-xs font-semibold flex items-center gap-1.5 hover:brightness-110 transition"
          >
            <Upload className="w-3.5 h-3.5" />
            <span>Upload Another Report</span>
          </button>
        </div>
      </div>

      {/* Urgent Notices from Original Report */}
      {activeReport.urgent_notices && activeReport.urgent_notices.length > 0 && (
        <div className="mx-6 mt-5 p-4 rounded-xl bg-red-50 dark:bg-red-900/25 border border-red-300 dark:border-red-700 text-red-900 dark:text-red-100 flex items-start gap-3">
          <AlertOctagon className="w-5 h-5 text-red-600 shrink-0 mt-0.5" />
          <div className="text-sm space-y-1">
            <div className="font-bold">Important Notice Printed in Original Report:</div>
            {activeReport.urgent_notices.map((u, i) => (
              <div key={i}>
                • {u.text} <span className="text-xs opacity-75">(Page {u.page})</span>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Dedicated "Listen to Your Report" Audio Section (4 Audio Languages Only; Website Remains English) */}
      <div className="px-6 pt-5">
        <ListenToReportPlayer reportId={activeReport.id} reportName={activeReport.display_name} />
      </div>

      {/* Grounded Q&A (on demand) */}
      {showAskPanel && (
        <div className="px-6 pt-5">
          <AskMyReport
            onJumpToPage={(pg) => {
              setSplitPage(pg);
              setShowOriginalCompare(true);
            }}
          />
        </div>
      )}

      {/* Report Body — 7 Clean Clinical / Document Sections */}
      <div className="p-6 space-y-7">
        {/* 1. REPORT OVERVIEW */}
        <section className="space-y-3">
          <h3 className="font-heading text-lg font-bold border-b border-slate-200 dark:border-white/10 pb-2">
            {numOverview}. {t('secOverview')}
          </h3>
          <p className="text-sm leading-relaxed">{overviewText}</p>

          <div className="overflow-x-auto rounded-xl border border-slate-200 dark:border-white/10">
            <table className="w-full text-xs sm:text-sm text-left">
              <tbody className="divide-y divide-slate-100 dark:divide-white/5">
                <tr>
                  <th className="py-2.5 px-4 font-semibold text-[#627D98] dark:text-slate-400 w-44 bg-slate-50/70 dark:bg-white/[0.02]">
                    File Name
                  </th>
                  <td className="py-2.5 px-4 font-medium">{activeReport.display_name}</td>
                  <th className="py-2.5 px-4 font-semibold text-[#627D98] dark:text-slate-400 w-44 bg-slate-50/70 dark:bg-white/[0.02]">
                    Report Type
                  </th>
                  <td className="py-2.5 px-4">{activeReport.report_category}</td>
                </tr>
                <tr>
                  <th className="py-2.5 px-4 font-semibold text-[#627D98] dark:text-slate-400 bg-slate-50/70 dark:bg-white/[0.02]">
                    Format &amp; Size
                  </th>
                  <td className="py-2.5 px-4">
                    {activeReport.file_type.toUpperCase()} •{' '}
                    {comp?.file_overview?.file_size_readable ||
                      `${Math.max(1, Math.round(activeReport.file_size / 1024))} KB`}
                  </td>
                  <th className="py-2.5 px-4 font-semibold text-[#627D98] dark:text-slate-400 bg-slate-50/70 dark:bg-white/[0.02]">
                    Report Date
                  </th>
                  <td className="py-2.5 px-4">
                    {activeReport.report_date || 'Not printed in document'}
                  </td>
                </tr>
                <tr>
                  <th className="py-2.5 px-4 font-semibold text-[#627D98] dark:text-slate-400 bg-slate-50/70 dark:bg-white/[0.02]">
                    Pages / Sections
                  </th>
                  <td className="py-2.5 px-4">{activeReport.page_count}</td>
                  <th className="py-2.5 px-4 font-semibold text-[#627D98] dark:text-slate-400 bg-slate-50/70 dark:bg-white/[0.02]">
                    Extraction Method
                  </th>
                  <td className="py-2.5 px-4">
                    {usedOcrAny ? 'Optical Character Recognition (OCR)' : 'Direct Document Extraction'} •{' '}
                    {comp?.ai_provider_label || activeSummary.mode_label}
                  </td>
                </tr>
              </tbody>
            </table>
          </div>

          {activeReport.warnings && activeReport.warnings.length > 0 && (
            <div className="p-3.5 rounded-xl bg-amber-50 dark:bg-amber-900/20 border border-amber-200 dark:border-amber-700/40 text-xs text-amber-900 dark:text-amber-200 space-y-1">
              <div className="font-semibold flex items-center gap-1.5">
                <Info className="w-4 h-4 text-amber-600 shrink-0" />
                <span>Extraction Notes (Please Verify):</span>
              </div>
              {activeReport.warnings.map((w, i) => (
                <div key={i}>• {w}</div>
              ))}
            </div>
          )}
        </section>

        {/* 2. IMPORTANT FINDINGS */}
        {keyFindings.length > 0 && (
          <section className="space-y-3">
            <h3 className="font-heading text-lg font-bold border-b border-slate-200 dark:border-white/10 pb-2">
              {numFindings}. {t('secFindings')}
            </h3>
            <ul className="space-y-2 text-sm list-disc pl-5 leading-relaxed">
              {keyFindings.slice(0, 10).map((f, idx) => (
                <li key={idx}>{f}</li>
              ))}
            </ul>
          </section>
        )}

        {/* 3. EXTRACTED INFORMATION */}
        {hasExtractedPages && (
          <section className="space-y-3">
            <div className="flex flex-wrap items-center justify-between gap-2 border-b border-slate-200 dark:border-white/10 pb-2">
              <button
                type="button"
                onClick={() => setExtractedOpen((o) => !o)}
                className="flex items-center gap-2 font-heading text-lg font-bold text-left"
              >
                {extractedOpen ? <ChevronDown className="w-4 h-4" /> : <ChevronRight className="w-4 h-4" />}
                <span>{numExtracted}. {t('secExtracted')}</span>
              </button>
              <div className="flex flex-wrap items-center gap-2">
                {hasPageImages && (
                  <button
                    type="button"
                    onClick={() => {
                      setExtractedOpen(true);
                      setShowOriginalCompare((v) => !v);
                    }}
                    className="px-3 py-1 rounded-lg border border-slate-300 dark:border-white/20 text-xs font-semibold hover:bg-slate-100 dark:hover:bg-white/10"
                  >
                    {showOriginalCompare ? 'Show Plain Extracted Text' : 'Compare With Original Document'}
                  </button>
                )}
              </div>
            </div>

            {extractedOpen && (
              <div className="space-y-4">
                <div className="flex flex-wrap items-center justify-between gap-3">
                  <span className="text-xs text-[#627D98] dark:text-slate-400">
                    Showing {filteredPages.length} of {activeReport.pages.length} page/section(s)
                  </span>
                  <div className="relative w-full sm:w-64">
                    <Search className="w-3.5 h-3.5 absolute left-3 top-1/2 -translate-y-1/2 text-slate-400" />
                    <input
                      value={contentSearch}
                      onChange={(e) => setContentSearch(e.target.value)}
                      placeholder="Search extracted text..."
                      className="w-full pl-8 pr-3 py-1.5 rounded-lg border border-slate-200 dark:border-white/15 bg-slate-50 dark:bg-white/5 text-xs"
                    />
                  </div>
                </div>

                {showOriginalCompare && hasPageImages ? (
                  <SplitReportReader
                    initialPage={splitPage}
                    onListenText={() => {
                      document.getElementById('listen-to-report')?.scrollIntoView({ behavior: 'smooth', block: 'center' });
                    }}
                  />
                ) : (
                  <div className="space-y-3">
                    {filteredPages.map((p) => (
                      <div
                        key={p.page_number}
                        className="rounded-xl border border-slate-200 dark:border-white/10 bg-slate-50/70 dark:bg-[#031525] p-4"
                      >
                        <div className="flex items-center justify-between text-xs font-semibold text-[#0066FF] dark:text-cyan mb-2">
                          <span>{p.label || `Page ${p.page_number}`}</span>
                          {p.used_ocr && <span>OCR Confidence: {p.avg_confidence}%</span>}
                        </div>
                        <pre className="text-xs font-mono whitespace-pre-wrap leading-relaxed max-h-72 overflow-y-auto">
                          {p.text?.trim()
                            ? p.text
                            : `No readable text could be extracted from ${p.label || `Page ${p.page_number}`}.`}
                        </pre>
                      </div>
                    ))}
                  </div>
                )}

                {hasEntities && entities && (
                  <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-3 text-xs pt-1">
                    {entities.dates?.length > 0 && (
                      <div className="p-3 rounded-xl border border-slate-200 dark:border-white/10">
                        <div className="font-bold mb-1">Dates Found</div>
                        <div className="text-[#627D98] dark:text-slate-300">{entities.dates.join(', ')}</div>
                      </div>
                    )}
                    {entities.named_entities?.length > 0 && (
                      <div className="p-3 rounded-xl border border-slate-200 dark:border-white/10">
                        <div className="font-bold mb-1">Headings / Entities</div>
                        <div className="text-[#627D98] dark:text-slate-300">
                          {entities.named_entities.slice(0, 8).join(', ')}
                        </div>
                      </div>
                    )}
                    {entities.monetary_values?.length > 0 && (
                      <div className="p-3 rounded-xl border border-slate-200 dark:border-white/10">
                        <div className="font-bold mb-1">Monetary Values</div>
                        <div className="text-[#627D98] dark:text-slate-300">
                          {entities.monetary_values.join(', ')}
                        </div>
                      </div>
                    )}
                  </div>
                )}
              </div>
            )}
          </section>
        )}

        {/* 4. VALUES AND OBSERVATIONS (Medical Lab Results OR Extracted Tables/Statistics) */}
        {(results.length > 0 || tables.length > 0) && (
          <section className="space-y-4">
            <h3 className="font-heading text-lg font-bold border-b border-slate-200 dark:border-white/10 pb-2">
              {numValues}. {t('secValues')}
            </h3>

            {results.length > 0 && (
              <div className="space-y-3">
                <div className="overflow-x-auto rounded-xl border border-slate-200 dark:border-white/10">
                  <table className="w-full text-sm text-left">
                    <thead className="bg-slate-50 dark:bg-white/5 text-xs text-[#627D98] dark:text-slate-300">
                      <tr>
                        <th className="py-2.5 px-3">Test / Parameter</th>
                        <th className="py-2.5 px-3">Measured Value</th>
                        <th className="py-2.5 px-3">Unit</th>
                        <th className="py-2.5 px-3">Printed Reference Range</th>
                        <th className="py-2.5 px-3">Observation</th>
                        <th className="py-2.5 px-3">Page</th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-slate-100 dark:divide-white/5">
                      {results.map((r) => (
                        <tr
                          key={r.id}
                          onClick={() => setSelectedResult(r)}
                          className="hover:bg-blue-50/40 dark:hover:bg-white/5 cursor-pointer"
                        >
                          <td className="py-2.5 px-3 font-semibold">{r.test_name}</td>
                          <td className="py-2.5 px-3 font-bold">{r.value_raw}</td>
                          <td className="py-2.5 px-3 text-xs">{r.unit || '—'}</td>
                          <td className="py-2.5 px-3 text-xs">{r.ref_range_raw || 'Not printed'}</td>
                          <td className="py-2.5 px-3">
                            <span
                              className={`px-2 py-0.5 rounded-full text-[11px] font-semibold border ${
                                STATUS_BADGE[r.status_label] || STATUS_BADGE.GREY
                              }`}
                            >
                              {r.status_label === 'GREEN'
                                ? 'Within Range'
                                : r.status_label === 'RED'
                                ? 'Critical Flag'
                                : r.status_label === 'AMBER'
                                ? r.direction === 'above'
                                  ? 'Above Range'
                                  : 'Below Range'
                                : r.status_label === 'BLUE'
                                ? 'Informational'
                                : 'Requires Review'}
                            </span>
                          </td>
                          <td className="py-2.5 px-3 text-xs">p.{r.page_number}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>

                {selectedResult && (
                  <div className="p-4 rounded-xl bg-blue-50/70 dark:bg-cyan/10 border border-blue-200 dark:border-cyan/25 text-sm space-y-1">
                    <div className="font-bold">
                      {selectedResult.test_name}: {selectedResult.value_raw} {selectedResult.unit || ''}
                    </div>
                    <div>{selectedResult.explanation}</div>
                    {hasPageImages && (
                      <button
                        type="button"
                        onClick={() => {
                          setSplitPage(selectedResult.page_number);
                          setShowOriginalCompare(true);
                        }}
                        className="text-xs font-semibold text-[#0066FF] dark:text-cyan hover:underline pt-1"
                      >
                        Verify on Original Page {selectedResult.page_number} →
                      </button>
                    )}
                  </div>
                )}
              </div>
            )}

            {numericStats.length > 0 && (
              <div className="overflow-x-auto rounded-xl border border-slate-200 dark:border-white/10">
                <table className="w-full text-sm text-left">
                  <thead className="bg-slate-50 dark:bg-white/5 text-xs text-[#627D98]">
                    <tr>
                      <th className="py-2.5 px-3">Source</th>
                      <th className="py-2.5 px-3">Column</th>
                      <th className="py-2.5 px-3">Count</th>
                      <th className="py-2.5 px-3">Total (Sum)</th>
                      <th className="py-2.5 px-3">Average</th>
                      <th className="py-2.5 px-3">Median</th>
                      <th className="py-2.5 px-3">Min – Max</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-100 dark:divide-white/5">
                    {numericStats.map((s, idx) => (
                      <tr key={idx}>
                        <td className="py-2 px-3 text-xs">{s.source}</td>
                        <td className="py-2 px-3 font-semibold">{s.column}</td>
                        <td className="py-2 px-3">{s.count}</td>
                        <td className="py-2 px-3 font-bold text-[#0066FF]">{s.sum}</td>
                        <td className="py-2 px-3">{s.mean}</td>
                        <td className="py-2 px-3">{s.median}</td>
                        <td className="py-2 px-3 text-xs">{s.min} – {s.max}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}

            {tables.length > 0 && results.length === 0 &&
              tables.map((tbl, tIdx) => (
                <div key={tIdx} className="space-y-2 overflow-x-auto rounded-xl border border-slate-200 dark:border-white/10 p-4">
                  <div className="flex items-center justify-between text-xs font-semibold">
                    <span>{tbl.title}</span>
                    <span className="text-[#627D98]">{tbl.total_rows} rows × {tbl.total_cols} cols</span>
                  </div>
                  <table className="w-full text-xs text-left border-collapse">
                    <thead>
                      <tr className="bg-slate-100 dark:bg-white/10">
                        {tbl.columns.map((c, ci) => (
                          <th key={ci} className="py-2 px-2.5 border border-slate-200 dark:border-white/10 font-semibold">
                            {c}
                          </th>
                        ))}
                      </tr>
                    </thead>
                    <tbody>
                      {tbl.rows.slice(0, 30).map((row, ri) => (
                        <tr key={ri}>
                          {row.map((cell, ci) => (
                            <td key={ci} className="py-1.5 px-2.5 border border-slate-200 dark:border-white/10">
                              {cell}
                            </td>
                          ))}
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              ))}
          </section>
        )}

        {/* 5. ABNORMAL OR IMPORTANT RESULTS (Only when applicable) */}
        {hasAbnormalSection && (
          <section className="space-y-3">
            <h3 className="font-heading text-lg font-bold border-b border-slate-200 dark:border-white/10 pb-2 text-amber-700 dark:text-amber-300 flex items-center gap-2">
              <AlertTriangle className="w-4 h-4 shrink-0" />
              <span>{numAbnormal}. {t('secAbnormal')}</span>
            </h3>

            {abnormalLabResults.length > 0 && (
              <div className="space-y-2">
                {abnormalLabResults.map((r) => (
                  <div
                    key={r.id}
                    className={`p-3.5 rounded-xl border text-sm ${
                      r.status_label === 'RED'
                        ? 'bg-red-50/80 border-red-200 text-red-900 dark:bg-red-900/20 dark:border-red-700/40 dark:text-red-100'
                        : 'bg-amber-50/80 border-amber-200 text-amber-900 dark:bg-amber-900/20 dark:border-amber-700/40 dark:text-amber-100'
                    }`}
                  >
                    <div className="font-bold">
                      {r.test_name}: {r.value_raw} {r.unit || ''} (Page {r.page_number})
                    </div>
                    <div className="text-xs mt-0.5">
                      Printed reference range: {r.ref_range_raw || 'Not printed'} — {r.explanation}
                    </div>
                  </div>
                ))}
              </div>
            )}

            {realAnomalies.length > 0 && results.length === 0 && (
              <ul className="space-y-1.5 text-sm list-disc pl-5">
                {realAnomalies.map((item, idx) => (
                  <li key={idx}>{item}</li>
                ))}
              </ul>
            )}
          </section>
        )}

        {/* 6. SIMPLE EXPLANATION */}
        <section className="space-y-4">
          <h3 className="font-heading text-lg font-bold border-b border-slate-200 dark:border-white/10 pb-2">
            {numSimple}. {t('secExplanation')}
          </h3>

          {comp?.detailed_content_explanation && (
            <p className="text-sm leading-relaxed">{comp.detailed_content_explanation}</p>
          )}

          {terms.length > 0 && (
            <div className="grid sm:grid-cols-2 gap-3">
              {terms.slice(0, 10).map((te) => (
                <div
                  key={te.id}
                  className="p-3.5 rounded-xl border border-slate-200 dark:border-white/10 bg-slate-50/60 dark:bg-white/[0.03] space-y-1"
                >
                  <div className="font-bold text-sm text-[#0066FF] dark:text-cyan">
                    {te.term}
                    {te.full_form && te.full_form !== te.term ? ` (${te.full_form})` : ''}
                  </div>
                  <div className="text-xs leading-relaxed">{te.simple_meaning}</div>
                  {te.reported_value && (
                    <div className="text-[11px] font-semibold text-[#627D98] dark:text-slate-400">
                      Reported: {te.reported_value} (Page {te.page_number})
                    </div>
                  )}
                </div>
              ))}
            </div>
          )}

          {activeSummary.preserved_negations && activeSummary.preserved_negations.length > 0 && (
            <div className="p-4 rounded-xl bg-emerald-50/70 dark:bg-emerald-900/15 border border-emerald-200 dark:border-emerald-700/40 text-xs space-y-1">
              <div className="font-bold text-emerald-800 dark:text-emerald-200">
                Normal / Negative Statements Preserved from Report:
              </div>
              {activeSummary.preserved_negations.map((n, i) => (
                <div key={i}>• {n}</div>
              ))}
            </div>
          )}
        </section>

        {/* 7. FINAL SUMMARY & EXPORT */}
        <section className="space-y-4">
          <h3 className="font-heading text-lg font-bold border-b border-slate-200 dark:border-white/10 pb-2">
            {numFinal}. {t('secSummary')}
          </h3>
          <div className="p-4 rounded-xl bg-blue-50/60 dark:bg-cyan/10 border border-blue-200 dark:border-cyan/25 text-sm leading-relaxed">
            {conclusionText}
          </div>

          {activeSummary.questions_for_doctor && activeSummary.questions_for_doctor.length > 0 && (
            <div className="space-y-1.5">
              <div className="text-xs font-bold uppercase tracking-wider text-[#627D98] dark:text-slate-400">
                {isMedicalReport ? 'Helpful Questions for Your Healthcare Provider' : 'Recommended Next Steps'}
              </div>
              <ul className="list-disc pl-5 text-sm space-y-1">
                {activeSummary.questions_for_doctor.map((q, i) => (
                  <li key={i}>{q}</li>
                ))}
              </ul>
            </div>
          )}

          {/* Medical Professional Review Reminder */}
          {isMedicalReport && (
            <div className="p-3.5 rounded-xl bg-slate-50 dark:bg-white/5 border border-slate-200 dark:border-white/15 text-xs flex items-start gap-2.5">
              <ShieldCheck className="w-4 h-4 text-[#0066FF] dark:text-cyan shrink-0 mt-0.5" />
              <span>
                <b>Important Reminder:</b> This analysis explains the contents of your uploaded report in simple language for informational purposes only. It is not a medical diagnosis. Please review all results with a qualified healthcare professional.
              </span>
            </div>
          )}

          {/* Download / Export Actions */}
          <div className="pt-2 flex flex-wrap items-center gap-2.5 border-t border-slate-200 dark:border-white/10">
            <button
              type="button"
              onClick={() => api.downloadFile(activeReport.id, 'pdf', 'en', activeReport.display_name).catch(() => {})}
              className="px-4 py-2 rounded-xl bg-[#0066FF] text-white text-xs font-semibold flex items-center gap-1.5 hover:brightness-110 transition"
            >
              <Download className="w-3.5 h-3.5" />
              <span>Download PDF (English)</span>
            </button>

            {hasTabularDownloads && (
              <>
                <button
                  type="button"
                  onClick={() => api.downloadFile(activeReport.id, 'csv', 'en', activeReport.display_name).catch(() => {})}
                  className="px-3.5 py-2 rounded-xl border border-slate-300 dark:border-white/20 text-xs font-semibold flex items-center gap-1.5 hover:bg-slate-50 dark:hover:bg-white/5"
                >
                  <Download className="w-3.5 h-3.5" />
                  <span>Export CSV</span>
                </button>
                <button
                  type="button"
                  onClick={() => api.downloadFile(activeReport.id, 'xlsx', 'en', activeReport.display_name).catch(() => {})}
                  className="px-3.5 py-2 rounded-xl border border-emerald-300 text-emerald-700 dark:text-emerald-300 text-xs font-semibold flex items-center gap-1.5 hover:bg-emerald-50 dark:hover:bg-emerald-900/20"
                >
                  <Download className="w-3.5 h-3.5" />
                  <span>Export Excel (.xlsx)</span>
                </button>
              </>
            )}

            <button
              type="button"
              onClick={() => window.print()}
              className="px-3.5 py-2 rounded-xl border border-slate-300 dark:border-white/20 text-xs font-semibold flex items-center gap-1.5 hover:bg-slate-50 dark:hover:bg-white/5"
            >
              <Printer className="w-3.5 h-3.5" />
              <span>Print</span>
            </button>
          </div>
        </section>
      </div>
    </div>
  );
};
