export interface LabResult {
  id: number;
  report_id: string;
  test_name: string;
  normalized_name: string;
  category: string;
  body_system: string;
  value_raw: string;
  value_numeric: number | null;
  comparator: string | null;
  unit: string | null;
  ref_range_raw: string | null;
  ref_low: number | null;
  ref_high: number | null;
  lab_flag: string | null;
  status_label: 'GREEN' | 'AMBER' | 'RED' | 'GREY' | 'BLUE';
  direction: string;
  needs_verification: boolean;
  ocr_confidence: number;
  user_corrected: boolean;
  original_value_raw?: string | null;
  page_number: number;
  bbox: number[] | null;
  explanation: string;
  source_line: string;
}

export interface TermExplanation {
  id: number;
  term: string;
  full_form: string;
  category: string;
  body_system: string;
  simple_meaning: string;
  purpose: string;
  reported_value: string | null;
  reference_range: string | null;
  finding_explanation: string | null;
  negation_preserved: boolean;
  negation_context: string | null;
  page_number: number;
}

export interface ReportPage {
  page_number: number;
  label?: string;
  width: number;
  height: number;
  image_url: string | null;
  text: string;
  lines: { text: string; bbox: number[] | null; confidence: number }[];
  used_ocr: boolean;
  avg_confidence: number;
  uncertain_tokens: { text: string; conf: number; bbox: number[] }[];
}

export interface ComprehensiveAnalysis {
  file_overview: {
    filename: string;
    file_type: string;
    file_size_bytes: number;
    file_size_readable: string;
    page_or_section_count: number;
    table_count: number;
    total_rows: number;
    word_count: number;
    line_count: number;
    char_count: number;
    extraction_status: string;
  };
  ai_status: 'ai_powered' | 'extraction_based';
  ai_provider_label: string;
  ai_configuration_note?: string | null;
  executive_summary: string;
  detailed_content_explanation: string;
  section_breakdown: {
    ref: string;
    page_number: number;
    word_count: number;
    used_ocr: boolean;
    ocr_confidence: number;
    summary: string;
  }[];
  key_findings: string[];
  topics_and_themes: { topic: string; mentions: number }[];
  entities_and_references: {
    named_entities: string[];
    dates: string[];
    emails: string[];
    urls: string[];
    monetary_values: string[];
  };
  statistical_analysis: {
    numeric_columns: {
      source: string;
      column: string;
      count: number;
      sum: number;
      mean: number;
      median: number;
      min: number;
      max: number;
      std_dev: number;
      trend: string;
      outliers: number[];
    }[];
    total_rows_analysed: number;
    total_missing_cells: number;
    total_duplicate_rows: number;
    charts: any[];
  };
  tables_analysis: {
    title: string;
    source_ref: string;
    columns: string[];
    rows: string[][];
    total_rows: number;
    total_cols: number;
    duplicate_rows: number;
    total_missing_cells: number;
    missing_by_col: Record<string, number>;
    numeric_stats: any[];
    categorical_stats: any[];
  }[];
  trends_and_patterns: string[];
  missing_info_and_gaps: string[];
  inconsistencies_and_anomalies: string[];
  potential_errors_and_duplicates: string[];
  important_insights: string[];
  risks_and_limitations: string[];
  recommendations: string[];
  final_conclusion: string;
}

export interface ReportDetail {
  id: string;
  display_name: string;
  original_filename: string;
  file_type: string;
  file_size: number;
  page_count: number;
  report_date: string | null;
  report_category: string;
  language: 'en' | 'kn' | 'hi';
  is_saved: boolean;
  is_sample: boolean;
  status: string;
  processing_mode: string;
  created_at: string;
  pages: ReportPage[];
  warnings: string[];
  sections: {
    findings?: { text: string; page: number }[];
    impressions?: { text: string; page: number }[];
    recommendations?: { text: string; page: number }[];
    negations?: { phrase: string; line: string; page: number }[];
    uncertainties?: { line: string; page: number }[];
    urgent_notices?: { text: string; page: number }[];
  };
  urgent_notices: { text: string; page: number }[];
  results: LabResult[];
  terms: TermExplanation[];
  comprehensive_analysis?: ComprehensiveAnalysis | null;
  disclaimer: string;
}

export interface VitalSign {
  name: string;
  value: string;
  unit: string;
  status: 'NORMAL' | 'ABNORMAL';
  direction: string;
  explanation: string;
}

export interface MedicalAnalysis {
  has_sufficient_medical_data: boolean;
  mode: string;
  mode_label: string;
  overall_health_assessment: string;
  normal_findings: string[];
  abnormal_findings: string[];
  medical_concerns: string[];
  recommendations: string[];
  doctor_consultation_advice: string;
  vitals: VitalSign[];
  disclaimer: string;
}

export interface TranslatedMedicalPayload {
  lang: string;
  language_name: string;
  engine: string;
  cached: boolean;
  medical_analysis: MedicalAnalysis;
  results_explanations: Record<string, string>;
  terms_explanations: Record<string, string>;
  urgent_notices: string[];
}

export interface ReportSummary {
  language?: string;
  mode: string;
  mode_label: string;
  overview: string;
  key_findings: string[];
  conclusion_explanation: string;
  preserved_negations: string[];
  preserved_uncertainties: string[];
  report_recommendations: string[];
  urgent_notices: { text: string; page: number }[];
  questions_for_doctor: string[];
  warnings: string[];
  disclaimer: string;
  medical_analysis?: MedicalAnalysis;
  localized_terms?: TermExplanation[];
  translation_limitation?: string | null;
}

export interface AppSettings {
  language: string;
  graphics_quality: 'high' | 'medium' | 'low';
  dark_mode: boolean;
  reduced_motion: boolean;
  large_text_mode: boolean;
  save_history_by_default: boolean;
  mask_patient_info: boolean;
  ollama_enabled: boolean;
  ollama_model: string;
  allow_external_translation: boolean;
  allow_external_voice: boolean;
  speech_rate: number;
  speech_volume: number;
}

export interface UserProfile {
  id: string;
  full_name: string;
  username: string;
  email: string;
  preferred_language: string;
  created_at?: string;
}

export interface DashboardStats {
  total_uploaded: number;
  total_analysed: number;
  processing_count: number;
  error_count: number;
  latest_status: string;
  latest_report_id: string | null;
}

export const API_ORIGIN = (import.meta.env.VITE_API_ORIGIN || '').replace(/\/+$/, '');
const BASE = `${API_ORIGIN}/api`;

export function resolveBackendUrl(path?: string | null): string {
  if (!path) return '';
  if (/^https?:\/\//i.test(path)) return path;
  return `${API_ORIGIN}${path.startsWith('/') ? path : `/${path}`}`;
}

export function getAuthHeaders(): Record<string, string> {
  const token = localStorage.getItem('amrs_auth_token');
  return token ? { Authorization: `Bearer ${token}` } : {};
}

async function handleJson<T>(res: Response): Promise<T> {
  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    if (res.status === 405 && !data.error && !data.reason) {
      throw new Error('Request failed (405): API endpoint rejected this request. Verify the backend service is deployed and routed for /api/*.');
    }
    throw new Error(data.error || data.reason || `Request failed (${res.status})`);
  }
  return data as T;
}

function authFetch(url: string, init: RequestInit = {}): Promise<Response> {
  const headers = {
    ...getAuthHeaders(),
    ...(init.headers ? (init.headers as Record<string, string>) : {}),
  };
  return fetch(url, { ...init, headers });
}

export const api = {
  health: () => authFetch(`${BASE}/health`).then(handleJson<any>),
  samples: () => authFetch(`${BASE}/samples`).then(handleJson<{ samples: any[] }>),
  uploadFile: (
    file: File,
    opts: {
      language: string;
      saveHistory: boolean;
      maskPatientInfo: boolean;
      onUploadProgress?: (pct: number) => void;
    }
  ) =>
    new Promise<any>((resolve, reject) => {
      const fd = new FormData();
      fd.append('file', file);
      fd.append('language', opts.language);
      fd.append('save_history', String(opts.saveHistory));
      fd.append('mask_patient_info', String(opts.maskPatientInfo));

      const xhr = new XMLHttpRequest();
      xhr.open('POST', `${BASE}/upload`);
      const headers = getAuthHeaders();
      Object.entries(headers).forEach(([k, v]) => xhr.setRequestHeader(k, v));

      xhr.upload.onprogress = (ev) => {
        if (ev.lengthComputable && opts.onUploadProgress) {
          opts.onUploadProgress(Math.round((ev.loaded / ev.total) * 100));
        }
      };
      xhr.onload = () => {
        let data: any = {};
        try {
          data = JSON.parse(xhr.responseText || '{}');
        } catch {
          data = {};
        }
        if (xhr.status >= 200 && xhr.status < 300) resolve(data);
        else if (xhr.status === 405 && !data.error) {
          reject(new Error('Upload failed (405): /api/upload rejected POST. Verify the backend service is deployed and routed for /api/*.'));
        } else reject(new Error(data.error || `Upload failed (${xhr.status})`));
      };
      xhr.onerror = () => reject(new Error('Network error while uploading file.'));
      xhr.send(fd);
    }),
  uploadSample: (filename: string, language: string, saveHistory = false) =>
    authFetch(`${BASE}/upload-sample`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ filename, language, save_history: saveHistory }),
    }).then(handleJson<any>),
  analyze: (reportId: string, language: string, saveHistory?: boolean) =>
    authFetch(`${BASE}/analyze`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ report_id: reportId, language, save_history: saveHistory }),
    }).then(handleJson<any>),
  status: (reportId: string) => authFetch(`${BASE}/status/${reportId}`).then(handleJson<any>),
  cancel: (reportId: string) => authFetch(`${BASE}/cancel/${reportId}`, { method: 'POST' }).then(handleJson<any>),
  getReport: (reportId: string) => authFetch(`${BASE}/report/${reportId}`).then(handleJson<ReportDetail>),
  getResults: (reportId: string) => authFetch(`${BASE}/results/${reportId}`).then(handleJson<any>),
  getSummary: (reportId: string, lang: string) =>
    authFetch(`${BASE}/summary/${reportId}?lang=${encodeURIComponent(lang)}`).then(handleJson<ReportSummary>),
  translateReport: (reportId: string, targetLang: string) =>
    authFetch(`${BASE}/translate`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ report_id: reportId, target_lang: targetLang }),
    }).then(handleJson<ReportSummary>),
  applyCorrections: (reportId: string, corrections: any[]) =>
    authFetch(`${BASE}/corrections/${reportId}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ corrections }),
    }).then(handleJson<any>),
  voiceStatus: () => authFetch(`${BASE}/voice/status`).then(handleJson<any>),
  translateMedicalReport: (reportId: string, lang: string) =>
    authFetch(`${BASE}/report/${reportId}/translate-medical`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ lang }),
    }).then(handleJson<TranslatedMedicalPayload>),
  generateAudioExplanation: (
    reportId: string,
    opts: { lang: string; rate?: number; volume?: number; voice_id?: string }
  ) =>
    authFetch(`${BASE}/report/${reportId}/audio-explanation`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(opts),
    }).then(handleJson<any>),
  synthesizeVoice: (text: string, lang: string, rate = 1.0, volume = 1.0, voiceId?: string) =>
    authFetch(`${BASE}/voice`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ text, lang, rate, volume, voice_id: voiceId }),
    }).then(handleJson<any>),
  askReport: (reportId: string, question: string, lang: string) =>
    authFetch(`${BASE}/ask`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ report_id: reportId, question, lang }),
    }).then(handleJson<{ answer: string; pages: number[]; mode: string; disclaimer: string }>),
  compareReports: (reportIds: string[]) =>
    authFetch(`${BASE}/compare`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ report_ids: reportIds }),
    }).then(handleJson<any>),
  getDictionary: (params: { q?: string; category?: string; letter?: string; lang?: string }) => {
    const sp = new URLSearchParams();
    if (params.q) sp.set('q', params.q);
    if (params.category) sp.set('category', params.category);
    if (params.letter) sp.set('letter', params.letter);
    if (params.lang) sp.set('lang', params.lang);
    return authFetch(`${BASE}/dictionary?${sp.toString()}`).then(handleJson<any>);
  },
  getHistory: (q = '', includeSession = true, includeSamples = false) =>
    authFetch(
      `${BASE}/history?q=${encodeURIComponent(q)}&include_session=${includeSession}&include_samples=${includeSamples}`
    ).then(handleJson<{ reports: any[]; stats?: DashboardStats }>),
  updateHistoryItem: (id: string, payload: { display_name?: string; is_saved?: boolean }) =>
    authFetch(`${BASE}/history/${id}`, {
      method: 'PATCH',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    }).then(handleJson<any>),
  deleteHistoryItem: (id: string) =>
    authFetch(`${BASE}/history/${id}`, { method: 'DELETE' }).then(handleJson<any>),
  clearHistory: () => authFetch(`${BASE}/history`, { method: 'DELETE' }).then(handleJson<any>),
  getSettings: () => authFetch(`${BASE}/settings`).then(handleJson<AppSettings>),
  updateSettings: (updates: Partial<AppSettings>) =>
    authFetch(`${BASE}/settings`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(updates),
    }).then(handleJson<AppSettings>),
  downloadUrl: (reportId: string, format: 'pdf' | 'csv' | 'xlsx', lang: string, inline = false) =>
    `${BASE}/download/${reportId}?format=${format}&lang=${lang}&inline=${inline}`,
  fetchBlobUrl: async (url: string): Promise<string> => {
    const res = await authFetch(resolveBackendUrl(url));
    if (!res.ok) throw new Error(`Request failed (${res.status})`);
    const blob = await res.blob();
    return URL.createObjectURL(blob);
  },
  downloadFile: async (
    reportId: string,
    format: 'pdf' | 'csv' | 'xlsx',
    lang: string,
    fallbackName = 'AMRS_report'
  ): Promise<void> => {
    const res = await authFetch(`${BASE}/download/${reportId}?format=${format}&lang=${lang}`);
    if (!res.ok) {
      const errData = await res.json().catch(() => ({}));
      throw new Error(errData.error || `Download failed (${res.status})`);
    }
    const blob = await res.blob();
    const cd = res.headers.get('Content-Disposition') || '';
    const match = cd.match(/filename\*?=(?:UTF-8'')?\"?([^";]+)\"?/i);
    const filename = match?.[1] || `${fallbackName}.${format}`;
    const objUrl = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = objUrl;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(objUrl), 5000);
  },
  register: (payload: {
    full_name: string;
    username: string;
    email: string;
    password: string;
    confirm_password?: string;
    preferred_language: string;
  }) =>
    fetch(`${BASE}/auth/register`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    }).then(handleJson<{ token: string; user: UserProfile }>),
  login: (payload: { identifier: string; password: string }) =>
    fetch(`${BASE}/auth/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    }).then(handleJson<{ token: string; user: UserProfile }>),
  getMe: () =>
    fetch(`${BASE}/auth/me`, { headers: getAuthHeaders() }).then(handleJson<{ user: UserProfile }>),
  updateProfile: (updates: { full_name?: string; username?: string; preferred_language?: string }) =>
    fetch(`${BASE}/auth/profile`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json', ...getAuthHeaders() },
      body: JSON.stringify(updates),
    }).then(handleJson<{ user: UserProfile }>),
  logout: () =>
    fetch(`${BASE}/auth/logout`, { method: 'POST', headers: getAuthHeaders() }).then(handleJson<any>),
};

