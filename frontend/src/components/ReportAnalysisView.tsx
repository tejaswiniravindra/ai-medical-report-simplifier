import React, { useMemo, useState } from 'react';
import {
  Stethoscope,
  CheckCircle2,
  AlertTriangle,
  AlertOctagon,
  HeartPulse,
  ClipboardList,
  Download,
  Printer,
  MessageSquare,
  Upload,
  ShieldCheck,
  Loader2,
  RefreshCw,
} from 'lucide-react';
import { useApp } from '../hooks/AppContext';
import { api, LabResult } from '../services/api';
import { REPORT_LABELS } from '../languages/reportLabels';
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
    audioLanguage,
    translatedMedical,
    translatingMedical,
    translationError,
    retryMedicalTranslation,
    loadingReport,
  } = useApp();

  const [selectedResult, setSelectedResult] = useState<LabResult | null>(null);
  const [showAskPanel, setShowAskPanel] = useState(false);

  const L = REPORT_LABELS[audioLanguage] || REPORT_LABELS.en;
  const activeTranslation =
    audioLanguage !== 'en' && translatedMedical?.lang === audioLanguage ? translatedMedical : null;

  const results = activeReport?.results || [];
  const terms = activeReport?.terms || [];
  const med = activeTranslation?.medical_analysis || activeSummary?.medical_analysis;

  const vitals = med?.vitals || [];

  const urgentNotices = useMemo(() => {
    if (activeTranslation?.urgent_notices?.length) {
      return activeTranslation.urgent_notices;
    }
    return (activeReport?.urgent_notices || []).map((u) => u.text);
  }, [activeTranslation, activeReport]);

  const normalFindings = useMemo(() => {
    if (med?.normal_findings) return med.normal_findings;
    return results
      .filter((r) => r.status_label === 'GREEN')
      .map(
        (r) =>
          `${r.test_name}: ${r.value_raw} ${r.unit || ''}${
            r.ref_range_raw ? ` (${L.refRangeCol}: ${r.ref_range_raw})` : ''
          }`
      );
  }, [med, results, L.refRangeCol]);

  const abnormalFindings = useMemo(() => {
    if (med?.abnormal_findings) return med.abnormal_findings;
    return results
      .filter((r) => r.status_label === 'AMBER' || r.status_label === 'RED')
      .map(
        (r) =>
          `${r.test_name}: ${r.value_raw} ${r.unit || ''}${
            r.ref_range_raw ? ` (${L.refRangeCol}: ${r.ref_range_raw})` : ''
          } — ${activeTranslation?.results_explanations?.[String(r.id)] || r.explanation}`
      );
  }, [med, results, activeTranslation, L.refRangeCol]);

  const medicalConcerns = useMemo(() => {
    if (med?.medical_concerns?.length) return med.medical_concerns;
    if (abnormalFindings.length > 0) return abnormalFindings.slice(0, 3);
    return [L.abnormalEmpty];
  }, [med, abnormalFindings, L.abnormalEmpty]);

  const recommendations = useMemo(() => {
    if (med?.recommendations?.length) return med.recommendations;
    if (activeSummary?.report_recommendations?.length) return activeSummary.report_recommendations;
    return [];
  }, [med, activeSummary]);

  const overallAssessment =
    med?.overall_health_assessment || activeSummary?.overview || '';

  const doctorAdvice =
    med?.doctor_consultation_advice || activeSummary?.conclusion_explanation || '';

  const getLabStatusText = (r: LabResult) => {
    if (r.status_label === 'GREEN') return L.statusNormal;
    if (r.status_label === 'RED') return L.statusCritical;
    if (r.status_label === 'AMBER') return r.direction === 'above' ? L.statusHigh : L.statusLow;
    if (r.status_label === 'BLUE') return L.statusInfo;
    return L.statusReview;
  };

  if (loadingReport) {
    return (
      <div className="bg-white dark:bg-[#071E34] text-[#102A43] dark:text-[#F5FAFF] rounded-2xl border border-slate-200 dark:border-cyan/20 p-10 text-center">
        <div className="inline-block w-7 h-7 border-2 border-[#0066FF] border-t-transparent rounded-full animate-spin mb-3" />
        <p className="text-sm font-semibold">{L.loadingMsg}</p>
      </div>
    );
  }

  if (!activeReport || !activeSummary) return null;

  return (
    <div
      data-testid="medical-report-view"
      data-lang={audioLanguage}
      className="bg-white dark:bg-[#071E34] text-[#102A43] dark:text-[#F5FAFF] rounded-2xl border border-slate-200 dark:border-cyan/20 shadow-sm overflow-hidden"
    >
      {/* Header — Synchronized with selectedLanguage */}
      <div className="px-6 py-5 border-b border-slate-200 dark:border-white/10 bg-slate-50/80 dark:bg-[#051B30] flex flex-wrap items-center justify-between gap-4">
        <div className="min-w-0">
          <div className="flex flex-wrap items-center gap-2.5">
            <Stethoscope className="w-5 h-5 text-[#0066FF] dark:text-cyan shrink-0" />
            <h2 className="font-heading text-xl font-bold">{L.headerTitle}</h2>
          </div>
          <p className="text-xs text-[#627D98] dark:text-slate-400 mt-1">{L.headerSubtitle}</p>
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
            <span>{L.askQuestion}</span>
          </button>

          <button
            type="button"
            onClick={onUploadAnother}
            className="px-3.5 py-1.5 rounded-lg bg-[#0066FF] text-white text-xs font-semibold flex items-center gap-1.5 hover:brightness-110 transition"
          >
            <Upload className="w-3.5 h-3.5" />
            <span>{L.uploadAnother}</span>
          </button>
        </div>
      </div>

      {/* Urgent Clinical Notices */}
      {urgentNotices.length > 0 && (
        <div className="mx-6 mt-5 p-4 rounded-xl bg-red-50 dark:bg-red-900/25 border border-red-300 dark:border-red-700 text-red-900 dark:text-red-100 flex items-start gap-3">
          <AlertOctagon className="w-5 h-5 text-red-600 shrink-0 mt-0.5" />
          <div className="text-sm space-y-1">
            <div className="font-bold">{L.urgentTitle}</div>
            {urgentNotices.map((txt, i) => (
              <div key={i}>• {txt}</div>
            ))}
          </div>
        </div>
      )}

      {/* 10-Language Synchronized Audio Player */}
      <div className="px-6 pt-5">
        <ListenToReportPlayer reportId={activeReport.id} reportName={L.headerTitle} />
      </div>

      {/* Translation Loading / Error Feedback */}
      {translatingMedical && audioLanguage !== 'en' && (
        <div className="mx-6 mt-4 p-3 rounded-xl bg-blue-50 dark:bg-cyan/10 border border-blue-200 dark:border-cyan/30 text-xs flex items-center gap-2 text-[#0066FF] dark:text-cyan font-semibold">
          <Loader2 className="w-4 h-4 animate-spin shrink-0" />
          <span>{L.translatingMsg}</span>
        </div>
      )}

      {translationError && !translatingMedical && audioLanguage !== 'en' && (
        <div className="mx-6 mt-4 p-3 rounded-xl bg-red-50 dark:bg-red-900/20 border border-red-300 dark:border-red-700/50 text-xs flex flex-wrap items-center justify-between gap-2 text-red-800 dark:text-red-200">
          <span className="flex items-center gap-2">
            <AlertTriangle className="w-4 h-4 shrink-0" />
            <span>{L.translationErrorMsg} ({translationError})</span>
          </span>
          <button
            type="button"
            onClick={retryMedicalTranslation}
            className="px-3 py-1 rounded-lg bg-red-600 text-white font-semibold flex items-center gap-1 hover:brightness-110"
          >
            <RefreshCw className="w-3 h-3" />
            <span>{L.retryBtn}</span>
          </button>
        </div>
      )}

      {/* Grounded Medical Q&A */}
      {showAskPanel && (
        <div className="px-6 pt-5">
          <AskMyReport onJumpToPage={() => {}} />
        </div>
      )}

      {/* Strictly Medical Analysis — 6 Required Sections (100% Translated) */}
      <div className="p-6 space-y-7">
        {/* 1. Overall Health Assessment */}
        <section className="space-y-3">
          <h3 className="font-heading text-lg font-bold border-b border-slate-200 dark:border-white/10 pb-2 flex items-center gap-2">
            <HeartPulse className="w-5 h-5 text-[#0066FF] dark:text-cyan shrink-0" />
            <span>{L.overallHeading}</span>
          </h3>
          <div className="p-4 rounded-xl bg-blue-50/60 dark:bg-cyan/10 border border-blue-200 dark:border-cyan/25 text-sm leading-relaxed">
            {overallAssessment}
          </div>

          {vitals.length > 0 && (
            <div className="overflow-x-auto rounded-xl border border-slate-200 dark:border-white/10">
              <table className="w-full text-sm text-left">
                <thead className="bg-slate-50 dark:bg-white/5 text-xs text-[#627D98] dark:text-slate-300">
                  <tr>
                    <th className="py-2.5 px-3">{L.vitalSignCol}</th>
                    <th className="py-2.5 px-3">{L.measuredValueCol}</th>
                    <th className="py-2.5 px-3">{L.statusCol}</th>
                    <th className="py-2.5 px-3">{L.interpretationCol}</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-100 dark:divide-white/5">
                  {vitals.map((v, idx) => (
                    <tr key={idx}>
                      <td className="py-2.5 px-3 font-semibold">{v.name}</td>
                      <td className="py-2.5 px-3 font-bold">
                        {v.value} {v.unit}
                      </td>
                      <td className="py-2.5 px-3">
                        <span
                          className={`px-2 py-0.5 rounded-full text-[11px] font-semibold border ${
                            v.status === 'NORMAL' ? STATUS_BADGE.GREEN : STATUS_BADGE.AMBER
                          }`}
                        >
                          {v.status === 'NORMAL' ? L.statusNormal : v.direction}
                        </span>
                      </td>
                      <td className="py-2.5 px-3 text-xs leading-relaxed">{v.explanation}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </section>

        {/* 2. Normal Findings */}
        <section className="space-y-3">
          <h3 className="font-heading text-lg font-bold border-b border-slate-200 dark:border-white/10 pb-2 text-emerald-700 dark:text-emerald-300 flex items-center gap-2">
            <CheckCircle2 className="w-5 h-5 shrink-0" />
            <span>{L.normalHeading}</span>
          </h3>
          {normalFindings.length > 0 ? (
            <ul className="space-y-2 text-sm list-disc pl-5 leading-relaxed">
              {normalFindings.map((item, idx) => (
                <li key={idx}>{item}</li>
              ))}
            </ul>
          ) : (
            <p className="text-sm text-[#627D98] dark:text-slate-400">{L.normalEmpty}</p>
          )}
        </section>

        {/* 3. Abnormal Findings */}
        <section className="space-y-3">
          <h3 className="font-heading text-lg font-bold border-b border-slate-200 dark:border-white/10 pb-2 text-amber-700 dark:text-amber-300 flex items-center gap-2">
            <AlertTriangle className="w-5 h-5 shrink-0" />
            <span>{L.abnormalHeading}</span>
          </h3>
          {abnormalFindings.length > 0 ? (
            <div className="space-y-2">
              {abnormalFindings.map((item, idx) => (
                <div
                  key={idx}
                  className="p-3.5 rounded-xl border bg-amber-50/80 border-amber-200 text-amber-900 dark:bg-amber-900/20 dark:border-amber-700/40 dark:text-amber-100 text-sm leading-relaxed"
                >
                  {item}
                </div>
              ))}
            </div>
          ) : (
            <p className="text-sm text-emerald-700 dark:text-emerald-300">{L.abnormalEmpty}</p>
          )}

          {/* Structured Lab Values Table — exact numbers, units, reference ranges preserved */}
          {results.length > 0 && (
            <div className="pt-2 space-y-3">
              <div className="overflow-x-auto rounded-xl border border-slate-200 dark:border-white/10">
                <table className="w-full text-sm text-left">
                  <thead className="bg-slate-50 dark:bg-white/5 text-xs text-[#627D98] dark:text-slate-300">
                    <tr>
                      <th className="py-2.5 px-3">{L.testCol}</th>
                      <th className="py-2.5 px-3">{L.valueCol}</th>
                      <th className="py-2.5 px-3">{L.unitCol}</th>
                      <th className="py-2.5 px-3">{L.refRangeCol}</th>
                      <th className="py-2.5 px-3">{L.statusCol}</th>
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
                        <td className="py-2.5 px-3 text-xs">{r.ref_range_raw || L.notPrinted}</td>
                        <td className="py-2.5 px-3">
                          <span
                            className={`px-2 py-0.5 rounded-full text-[11px] font-semibold border ${
                              STATUS_BADGE[r.status_label] || STATUS_BADGE.GREY
                            }`}
                          >
                            {getLabStatusText(r)}
                          </span>
                        </td>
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
                  <div>
                    {activeTranslation?.results_explanations?.[String(selectedResult.id)] ||
                      selectedResult.explanation}
                  </div>
                </div>
              )}
            </div>
          )}
        </section>

        {/* 4. Medical Concerns */}
        <section className="space-y-3">
          <h3 className="font-heading text-lg font-bold border-b border-slate-200 dark:border-white/10 pb-2 flex items-center gap-2">
            <AlertOctagon className="w-5 h-5 text-[#0066FF] dark:text-cyan shrink-0" />
            <span>{L.concernsHeading}</span>
          </h3>
          <ul className="space-y-2 text-sm list-disc pl-5 leading-relaxed">
            {medicalConcerns.map((item, idx) => (
              <li key={idx}>{item}</li>
            ))}
          </ul>

          {terms.length > 0 && (
            <div className="grid sm:grid-cols-2 gap-3 pt-1">
              {terms.slice(0, 8).map((te) => (
                <div
                  key={te.id}
                  className="p-3.5 rounded-xl border border-slate-200 dark:border-white/10 bg-slate-50/60 dark:bg-white/[0.03] space-y-1"
                >
                  <div className="font-bold text-sm text-[#0066FF] dark:text-cyan">
                    {te.term}
                    {te.full_form && te.full_form !== te.term ? ` (${te.full_form})` : ''}
                  </div>
                  <div className="text-xs leading-relaxed">
                    {activeTranslation?.terms_explanations?.[String(te.id)] || te.simple_meaning}
                  </div>
                </div>
              ))}
            </div>
          )}
        </section>

        {/* 5. Recommendations */}
        <section className="space-y-3">
          <h3 className="font-heading text-lg font-bold border-b border-slate-200 dark:border-white/10 pb-2 flex items-center gap-2">
            <ClipboardList className="w-5 h-5 text-[#0066FF] dark:text-cyan shrink-0" />
            <span>{L.recommendationsHeading}</span>
          </h3>
          <ul className="space-y-2 text-sm list-disc pl-5 leading-relaxed">
            {recommendations.map((item, idx) => (
              <li key={idx}>{item}</li>
            ))}
          </ul>
        </section>

        {/* 6. Doctor Consultation Advice */}
        <section className="space-y-4">
          <h3 className="font-heading text-lg font-bold border-b border-slate-200 dark:border-white/10 pb-2 flex items-center gap-2">
            <Stethoscope className="w-5 h-5 text-[#0066FF] dark:text-cyan shrink-0" />
            <span>{L.doctorAdviceHeading}</span>
          </h3>
          <div className="p-4 rounded-xl bg-slate-50 dark:bg-white/5 border border-slate-200 dark:border-white/15 text-sm leading-relaxed">
            {doctorAdvice}
          </div>

          <div className="p-3.5 rounded-xl bg-slate-50 dark:bg-white/5 border border-slate-200 dark:border-white/15 text-xs flex items-start gap-2.5">
            <ShieldCheck className="w-4 h-4 text-[#0066FF] dark:text-cyan shrink-0 mt-0.5" />
            <span>
              <b>{L.reminderTitle}</b> {L.reminderBody}
            </span>
          </div>

          {/* Export / Print */}
          <div className="pt-2 flex flex-wrap items-center gap-2.5 border-t border-slate-200 dark:border-white/10">
            <button
              type="button"
              onClick={() => api.downloadFile(activeReport.id, 'pdf', audioLanguage, 'medical_analysis').catch(() => {})}
              className="px-4 py-2 rounded-xl bg-[#0066FF] text-white text-xs font-semibold flex items-center gap-1.5 hover:brightness-110 transition"
            >
              <Download className="w-3.5 h-3.5" />
              <span>{L.downloadPdf}</span>
            </button>

            {results.length > 0 && (
              <>
                <button
                  type="button"
                  onClick={() => api.downloadFile(activeReport.id, 'csv', audioLanguage, 'medical_analysis').catch(() => {})}
                  className="px-3.5 py-2 rounded-xl border border-slate-300 dark:border-white/20 text-xs font-semibold flex items-center gap-1.5 hover:bg-slate-50 dark:hover:bg-white/5"
                >
                  <Download className="w-3.5 h-3.5" />
                  <span>{L.exportCsv}</span>
                </button>
                <button
                  type="button"
                  onClick={() => api.downloadFile(activeReport.id, 'xlsx', audioLanguage, 'medical_analysis').catch(() => {})}
                  className="px-3.5 py-2 rounded-xl border border-emerald-300 text-emerald-700 dark:text-emerald-300 text-xs font-semibold flex items-center gap-1.5 hover:bg-emerald-50 dark:hover:bg-emerald-900/20"
                >
                  <Download className="w-3.5 h-3.5" />
                  <span>{L.exportExcel}</span>
                </button>
              </>
            )}

            <button
              type="button"
              onClick={() => window.print()}
              className="px-3.5 py-2 rounded-xl border border-slate-300 dark:border-white/20 text-xs font-semibold flex items-center gap-1.5 hover:bg-slate-50 dark:hover:bg-white/5"
            >
              <Printer className="w-3.5 h-3.5" />
              <span>{L.printBtn}</span>
            </button>
          </div>
        </section>
      </div>
    </div>
  );
};
