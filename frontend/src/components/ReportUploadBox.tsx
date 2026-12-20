import React, { useEffect, useRef, useState } from 'react';
import {
  UploadCloud,
  FileText,
  Image as ImageIcon,
  FileSpreadsheet,
  FileCode2,
  RotateCw,
  Maximize2,
  Trash2,
  Play,
  XCircle,
  AlertTriangle,
  CheckCircle2,
  X,
  FolderOpen,
  RotateCcw,
} from 'lucide-react';
import { useApp } from '../hooks/AppContext';
import { api } from '../services/api';

const ACCEPTED_EXTS = [
  'pdf', 'jpg', 'jpeg', 'png',
  'docx', 'doc', 'xlsx', 'xls', 'csv',
  'txt', 'json', 'xml', 'pptx', 'ppt', 'md',
];

const ACCEPT_ATTR = ACCEPTED_EXTS.map((e) => `.${e}`).join(',');

const STAGE_LABELS: Record<string, string> = {
  queued: 'Ready to analyse',
  uploading_document: 'Uploading file',
  reading_pages: 'Reading document pages',
  extracting_text: 'Extracting text & running OCR',
  identifying_terms: 'Identifying findings & terminology',
  checking_ranges: 'Checking printed values & ranges',
  generating_explanations: 'Preparing simple explanation',
  preparing_language: 'Applying language settings',
  generating_summary: 'Finalizing report',
  completed: 'Analysis complete',
  error: 'Unable to read file',
  cancelled: 'Cancelled',
};

interface QueuedFile {
  localId: string;
  file: File;
  ext: string;
  previewUrl: string | null;
  rotation: number;
  stage: string;
  percent: number;
  status: 'queued' | 'uploading' | 'processing' | 'completed' | 'error' | 'cancelled';
  reportId: string | null;
  error: string | null;
}

interface ReportUploadBoxProps {
  variant?: 'dark' | 'light';
  onAnalysed?: (reportId: string) => void;
}

export const ReportUploadBox: React.FC<ReportUploadBoxProps> = ({
  variant = 'light',
  onAnalysed,
}) => {
  const { settings, loadReport, refreshHistory, t } = useApp();
  const fileInputRef = useRef<HTMLInputElement>(null);
  const replaceInputRef = useRef<HTMLInputElement>(null);
  const [replaceTargetId, setReplaceTargetId] = useState<string | null>(null);

  const [queue, setQueue] = useState<QueuedFile[]>([]);
  const [enlargedUrl, setEnlargedUrl] = useState<{ url: string; rotation: number } | null>(null);
  const [maskInfo, setMaskInfo] = useState(settings.mask_patient_info);
  const [dragActive, setDragActive] = useState(false);
  const [isRunningAll, setIsRunningAll] = useState(false);
  const [globalError, setGlobalError] = useState<string | null>(null);

  const isDark = variant === 'dark';

  useEffect(() => {
    return () => {
      queue.forEach((q) => {
        if (q.previewUrl) URL.revokeObjectURL(q.previewUrl);
      });
    };
  }, []);

  const addFilesToQueue = (fileList: FileList | File[]) => {
    setGlobalError(null);
    const maxBytes = 20 * 1024 * 1024;
    const incoming = Array.from(fileList);
    const added: QueuedFile[] = [];
    const rejected: string[] = [];

    for (const file of incoming) {
      const ext = file.name.split('.').pop()?.toLowerCase() || '';
      if (!ACCEPTED_EXTS.includes(ext)) {
        rejected.push(
          `'${file.name}' is not a supported format (.${ext}). Please upload PDF, JPG, JPEG, PNG, or standard document files.`
        );
        continue;
      }
      if (file.size === 0) {
        rejected.push(`'${file.name}' is empty (0 bytes) and cannot be read.`);
        continue;
      }
      if (file.size > maxBytes) {
        rejected.push(`'${file.name}' exceeds the 20 MB upload limit.`);
        continue;
      }

      const isImg = ['png', 'jpg', 'jpeg'].includes(ext);
      added.push({
        localId: `${Date.now()}_${Math.random().toString(36).slice(2, 8)}`,
        file,
        ext,
        previewUrl: isImg ? URL.createObjectURL(file) : null,
        rotation: 0,
        stage: 'queued',
        percent: 0,
        status: 'queued',
        reportId: null,
        error: null,
      });
    }

    if (rejected.length > 0) {
      setGlobalError(rejected.join(' '));
    }
    if (added.length > 0) {
      setQueue((prev) => [...prev, ...added]);
    }
  };

  const updateItem = (localId: string, patch: Partial<QueuedFile>) => {
    setQueue((prev) => prev.map((item) => (item.localId === localId ? { ...item, ...patch } : item)));
  };

  const removeItem = (localId: string) => {
    setQueue((prev) => {
      const target = prev.find((x) => x.localId === localId);
      if (target?.previewUrl) URL.revokeObjectURL(target.previewUrl);
      return prev.filter((x) => x.localId !== localId);
    });
  };

  const rotateImageFileIfNeeded = async (file: File, deg: number): Promise<File> => {
    if (deg % 360 === 0 || !file.type.startsWith('image/')) return file;
    return new Promise((resolve) => {
      const img = new Image();
      img.onload = () => {
        const canvas = document.createElement('canvas');
        const rad = (deg * Math.PI) / 180;
        const swap = deg % 180 !== 0;
        canvas.width = swap ? img.height : img.width;
        canvas.height = swap ? img.width : img.height;
        const ctx = canvas.getContext('2d');
        if (!ctx) return resolve(file);
        ctx.translate(canvas.width / 2, canvas.height / 2);
        ctx.rotate(rad);
        ctx.drawImage(img, -img.width / 2, -img.height / 2);
        canvas.toBlob((blob) => {
          if (!blob) return resolve(file);
          resolve(new File([blob], file.name, { type: file.type || 'image/png' }));
        }, file.type || 'image/png');
      };
      img.onerror = () => resolve(file);
      img.src = URL.createObjectURL(file);
    });
  };

  const processSingleItem = async (item: QueuedFile): Promise<string | null> => {
    updateItem(item.localId, { status: 'uploading', stage: 'uploading_document', percent: 5, error: null });
    try {
      const fileToSend = await rotateImageFileIfNeeded(item.file, item.rotation);
      const up = await api.uploadFile(fileToSend, {
        language: 'en',
        saveHistory: true,
        maskPatientInfo: maskInfo,
        onUploadProgress: (pct) => {
          updateItem(item.localId, { percent: Math.max(5, Math.round(pct * 0.12)) });
        },
      });
      const rid = up.report_id as string;
      updateItem(item.localId, { reportId: rid, status: 'processing', stage: 'reading_pages', percent: 14 });
      refreshHistory();

      await api.analyze(rid, 'en', true);

      while (true) {
        await new Promise((r) => setTimeout(r, 320));
        const st = await api.status(rid);
        updateItem(item.localId, {
          stage: st.progress_stage || 'extracting_text',
          percent: st.progress_percent ?? 25,
        });

        if (st.status === 'completed') {
          updateItem(item.localId, { status: 'completed', stage: 'completed', percent: 100 });
          await loadReport(rid);
          return rid;
        }
        if (st.status === 'cancelled') {
          updateItem(item.localId, { status: 'cancelled', stage: 'cancelled', error: 'Analysis was cancelled.' });
          return null;
        }
        if (st.status === 'error') {
          updateItem(item.localId, {
            status: 'error',
            stage: 'error',
            error: st.error_message || 'This file could not be read. Please upload a clearer report.',
          });
          return null;
        }
      }
    } catch (err: any) {
      updateItem(item.localId, {
        status: 'error',
        stage: 'error',
        error: err?.message || 'Upload or analysis failed. Please check the file and try again.',
      });
      return null;
    }
  };

  const handleAnalyseAll = async () => {
    const pending = queue.filter((q) => q.status === 'queued' || q.status === 'error' || q.status === 'cancelled');
    if (pending.length === 0 || isRunningAll) return;

    setIsRunningAll(true);
    setGlobalError(null);
    let lastCompletedId: string | null = null;
    for (const item of pending) {
      const rid = await processSingleItem(item);
      if (rid) lastCompletedId = rid;
    }
    setIsRunningAll(false);

    if (lastCompletedId && onAnalysed) {
      onAnalysed(lastCompletedId);
    }
  };

  const handleCancelActive = async () => {
    for (const item of queue) {
      if (item.reportId && item.status === 'processing') {
        await api.cancel(item.reportId).catch(() => {});
      }
    }
    setIsRunningAll(false);
  };

  const getFileIcon = (ext: string) => {
    if (['png', 'jpg', 'jpeg'].includes(ext)) return <ImageIcon className="w-5 h-5 text-[#00D9FF] shrink-0" />;
    if (['xlsx', 'xls', 'csv'].includes(ext)) return <FileSpreadsheet className="w-5 h-5 text-emerald-500 shrink-0" />;
    if (['json', 'xml', 'md'].includes(ext)) return <FileCode2 className="w-5 h-5 text-amber-500 shrink-0" />;
    return <FileText className="w-5 h-5 text-[#0077FF] shrink-0" />;
  };

  const cardClass = isDark
    ? 'bg-[#041B2E]/85 backdrop-blur-xl border border-cyan/25 text-[#F5FAFF] rounded-2xl p-6 space-y-5 shadow-2xl'
    : 'bg-white dark:bg-[#071E34] border border-slate-200 dark:border-cyan/20 text-[#102A43] dark:text-[#F5FAFF] rounded-2xl p-6 space-y-5 shadow-sm';

  const mutedText = isDark ? 'text-slate-300' : 'text-[#627D98] dark:text-slate-400';

  return (
    <>
      <div className={cardClass}>
        <input
          ref={fileInputRef}
          data-testid="primary-file-input"
          type="file"
          multiple
          accept={ACCEPT_ATTR}
          className="hidden"
          onChange={(e) => {
            if (e.target.files?.length) addFilesToQueue(e.target.files);
            e.target.value = '';
          }}
        />
        <input
          ref={replaceInputRef}
          type="file"
          accept={ACCEPT_ATTR}
          className="hidden"
          onChange={(e) => {
            const newFile = e.target.files?.[0];
            if (newFile && replaceTargetId) {
              const ext = newFile.name.split('.').pop()?.toLowerCase() || '';
              if (!ACCEPTED_EXTS.includes(ext)) {
                setGlobalError(`'${newFile.name}' is not a supported format (.${ext}).`);
              } else if (newFile.size === 0 || newFile.size > 20 * 1024 * 1024) {
                setGlobalError(`'${newFile.name}' must be non-empty and under 20 MB.`);
              } else {
                const isImg = ['png', 'jpg', 'jpeg'].includes(ext);
                setQueue((prev) =>
                  prev.map((q) => {
                    if (q.localId !== replaceTargetId) return q;
                    if (q.previewUrl) URL.revokeObjectURL(q.previewUrl);
                    return {
                      ...q,
                      file: newFile,
                      ext,
                      previewUrl: isImg ? URL.createObjectURL(newFile) : null,
                      rotation: 0,
                      stage: 'queued',
                      percent: 0,
                      status: 'queued',
                      reportId: null,
                      error: null,
                    };
                  })
                );
              }
            }
            setReplaceTargetId(null);
            e.target.value = '';
          }}
        />

        {/* Dropzone */}
        <div
          onDragOver={(e) => {
            e.preventDefault();
            setDragActive(true);
          }}
          onDragLeave={() => setDragActive(false)}
          onDrop={(e) => {
            e.preventDefault();
            setDragActive(false);
            if (e.dataTransfer.files?.length) addFilesToQueue(e.dataTransfer.files);
          }}
          onClick={() => fileInputRef.current?.click()}
          className={`border-2 border-dashed rounded-xl p-7 text-center cursor-pointer transition ${
            dragActive
              ? 'border-[#00D9FF] bg-[#0077FF]/10'
              : isDark
              ? 'border-cyan/30 hover:border-[#00D9FF] bg-white/[0.02]'
              : 'border-slate-300 dark:border-cyan/25 hover:border-[#0066FF]'
          }`}
        >
          <UploadCloud className={`w-10 h-10 mx-auto mb-2.5 ${isDark ? 'text-[#00D9FF]' : 'text-[#0066FF] dark:text-cyan'}`} />
          <p className="font-heading font-semibold text-base mb-1">
            Drag &amp; drop your report file here
          </p>
          <p className={`text-xs mb-4 ${mutedText}`}>
            Supports PDF, JPG, JPEG, PNG, as well as DOCX, XLSX, CSV, TXT, JSON, XML, PPTX (max 20 MB)
          </p>
          <button
            type="button"
            onClick={(e) => {
              e.stopPropagation();
              fileInputRef.current?.click();
            }}
            className="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-[#0066FF] text-white text-sm font-semibold hover:brightness-110 transition"
          >
            <FolderOpen className="w-4 h-4" />
            <span>Browse Files</span>
          </button>
        </div>

        {/* Selected Files */}
        {queue.length > 0 && (
          <div className="space-y-3">
            <div className={`flex items-center justify-between text-xs font-semibold ${mutedText}`}>
              <span>Selected Report{queue.length > 1 ? `s (${queue.length})` : ''}</span>
              {!isRunningAll && (
                <button
                  onClick={() => {
                    queue.forEach((q) => q.previewUrl && URL.revokeObjectURL(q.previewUrl));
                    setQueue([]);
                  }}
                  className="text-red-400 hover:underline"
                >
                  Clear All
                </button>
              )}
            </div>

            {queue.map((item) => (
              <div
                key={item.localId}
                className={`rounded-xl border p-3.5 space-y-2.5 ${
                  isDark ? 'border-white/15 bg-white/[0.03]' : 'border-slate-200 dark:border-white/15'
                }`}
              >
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <div className="flex items-center gap-3 min-w-0">
                    {getFileIcon(item.ext)}
                    <div className="min-w-0">
                      <div className="font-semibold text-sm truncate max-w-[260px] sm:max-w-sm">
                        {item.file.name}
                      </div>
                      <div className={`text-xs flex flex-wrap gap-2 ${mutedText}`}>
                        <span>{item.ext.toUpperCase()}</span>
                        <span>• {(item.file.size / 1024).toFixed(1)} KB</span>
                        {item.file.type && <span>• {item.file.type}</span>}
                      </div>
                    </div>
                  </div>

                  <div className="flex items-center gap-1.5">
                    {item.previewUrl && item.status === 'queued' && (
                      <>
                        <button
                          type="button"
                          onClick={() => updateItem(item.localId, { rotation: (item.rotation + 90) % 360 })}
                          className="p-1.5 rounded-lg border border-slate-300/30 hover:bg-white/10"
                          title="Rotate 90°"
                        >
                          <RotateCw className="w-3.5 h-3.5" />
                        </button>
                        <button
                          type="button"
                          onClick={() => setEnlargedUrl({ url: item.previewUrl!, rotation: item.rotation })}
                          className="p-1.5 rounded-lg border border-slate-300/30 hover:bg-white/10"
                          title="Enlarge Preview"
                        >
                          <Maximize2 className="w-3.5 h-3.5" />
                        </button>
                      </>
                    )}
                    {item.status === 'error' && (
                      <button
                        type="button"
                        onClick={() => fileInputRef.current?.click()}
                        className="px-2.5 py-1 rounded-lg bg-[#0066FF] text-white text-xs font-semibold flex items-center gap-1"
                      >
                        <RotateCcw className="w-3 h-3" /> Upload Again
                      </button>
                    )}
                    {item.status === 'completed' && item.reportId && onAnalysed && (
                      <button
                        type="button"
                        onClick={async () => {
                          await loadReport(item.reportId!);
                          onAnalysed(item.reportId!);
                        }}
                        className="px-2.5 py-1 rounded-lg bg-emerald-600 text-white text-xs font-semibold"
                      >
                        View Report
                      </button>
                    )}
                    {item.status !== 'uploading' && item.status !== 'processing' && (
                      <>
                        <button
                          type="button"
                          onClick={() => {
                            setReplaceTargetId(item.localId);
                            replaceInputRef.current?.click();
                          }}
                          className="px-2 py-1 rounded-lg border border-slate-300/40 text-[11px] font-semibold hover:bg-white/10"
                          title="Replace file"
                        >
                          Replace
                        </button>
                        <button
                          type="button"
                          onClick={() => removeItem(item.localId)}
                          className="p-1.5 rounded-lg border border-red-400/30 text-red-400 hover:bg-red-500/10"
                          title="Remove file"
                        >
                          <Trash2 className="w-3.5 h-3.5" />
                        </button>
                      </>
                    )}
                  </div>
                </div>

                {item.previewUrl && (
                  <div className="bg-black/20 rounded-lg p-2 flex justify-center max-h-36 overflow-hidden">
                    <img
                      src={item.previewUrl}
                      alt={item.file.name}
                      className="max-h-32 object-contain"
                      style={{ transform: `rotate(${item.rotation}deg)` }}
                    />
                  </div>
                )}

                {(item.status === 'uploading' || item.status === 'processing' || item.status === 'completed') && (
                  <div className="space-y-1">
                    <div className="flex justify-between text-[11px] font-semibold">
                      <span className="flex items-center gap-1.5">
                        {item.status === 'completed' && <CheckCircle2 className="w-3.5 h-3.5 text-emerald-500" />}
                        <span>{STAGE_LABELS[item.stage] || item.stage}</span>
                      </span>
                      <span>{item.percent}%</span>
                    </div>
                    <div className="w-full h-1.5 rounded-full bg-slate-200/20 overflow-hidden">
                      <div
                        className={`h-full transition-all duration-300 ${
                          item.status === 'completed' ? 'bg-emerald-500' : 'bg-[#0077FF]'
                        }`}
                        style={{ width: `${item.percent}%` }}
                      />
                    </div>
                  </div>
                )}

                {item.error && (
                  <div className="p-3 rounded-lg bg-red-500/15 border border-red-400/35 text-xs text-red-200 dark:text-red-200 flex items-start gap-2">
                    <AlertTriangle className="w-4 h-4 shrink-0 mt-0.5 text-red-400" />
                    <span className={isDark ? 'text-red-100' : 'text-red-700 dark:text-red-200'}>{item.error}</span>
                  </div>
                )}
              </div>
            ))}
          </div>
        )}

        {/* Privacy Option */}
        <label
          className={`flex items-center gap-2.5 px-3.5 py-2.5 rounded-xl border text-xs cursor-pointer ${
            isDark ? 'border-white/15 bg-white/[0.02]' : 'border-slate-200 dark:border-white/15'
          }`}
        >
          <input type="checkbox" checked={maskInfo} onChange={(e) => setMaskInfo(e.target.checked)} />
          <span>Mask patient name &amp; IDs automatically</span>
        </label>

        {globalError && (
          <div className="p-3 rounded-xl bg-red-500/15 border border-red-400/40 text-xs flex items-start gap-2">
            <AlertTriangle className="w-4 h-4 shrink-0 text-red-400 mt-0.5" />
            <span className={isDark ? 'text-red-100' : 'text-red-700 dark:text-red-200'}>{globalError}</span>
          </div>
        )}

        {/* Analyse / Cancel Buttons */}
        <div className="flex flex-wrap gap-3">
          <button
            type="button"
            onClick={handleAnalyseAll}
            disabled={queue.filter((q) => q.status !== 'completed').length === 0 || isRunningAll}
            className="flex-1 py-3 px-5 rounded-xl bg-[#0066FF] text-white font-semibold text-sm flex items-center justify-center gap-2 hover:brightness-110 disabled:opacity-50 transition"
          >
            <Play className="w-4 h-4" />
            <span>
              {isRunningAll
                ? 'Reading & Analysing Report...'
                : queue.length > 1
                ? `Analyse Reports (${queue.length})`
                : t('analyseBtn')}
            </span>
          </button>
          {isRunningAll && (
            <button
              type="button"
              onClick={handleCancelActive}
              className="py-3 px-4 rounded-xl border border-red-400/50 text-red-400 text-sm font-semibold flex items-center gap-1.5"
            >
              <XCircle className="w-4 h-4" />
              <span>{t('cancelBtn')}</span>
            </button>
          )}
        </div>
      </div>

      {/* Image Preview Modal */}
      {enlargedUrl && (
        <div
          className="fixed inset-0 z-50 bg-black/80 flex items-center justify-center p-4"
          onClick={() => setEnlargedUrl(null)}
        >
          <button
            className="absolute top-4 right-4 p-2 rounded-full bg-white/15 text-white"
            onClick={() => setEnlargedUrl(null)}
          >
            <X className="w-6 h-6" />
          </button>
          <img
            src={enlargedUrl.url}
            alt="Uploaded report preview"
            className="max-h-[90vh] max-w-[90vw] object-contain"
            style={{ transform: `rotate(${enlargedUrl.rotation}deg)` }}
          />
        </div>
      )}
    </>
  );
};

