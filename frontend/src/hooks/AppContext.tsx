import React, { createContext, useContext, useState, useEffect, useCallback, useRef } from 'react';
import {
  api,
  AppSettings,
  DashboardStats,
  ReportDetail,
  ReportSummary,
  TranslatedMedicalPayload,
  UserProfile,
} from '../services/api';
import { AudioLangCode, LangCode, UI_STRINGS } from '../languages/uiStrings';

interface AppContextType {
  language: LangCode;
  audioLanguage: AudioLangCode;
  setAudioLanguage: (lang: AudioLangCode) => void;
  t: (key: string) => string;
  settings: AppSettings;
  updateAppSettings: (updates: Partial<AppSettings>) => Promise<void>;
  activeReportId: string | null;
  activeReport: ReportDetail | null;
  activeSummary: ReportSummary | null;
  translatedMedical: TranslatedMedicalPayload | null;
  translatingMedical: boolean;
  translationError: string | null;
  retryMedicalTranslation: () => void;
  sessionReports: { id: string; display_name: string; file_type: string }[];
  userHistory: any[];
  dashboardStats: DashboardStats;
  refreshHistory: () => Promise<void>;
  deleteHistoryReport: (reportId: string) => Promise<void>;
  loadingReport: boolean;
  loadReport: (reportId: string) => Promise<void>;
  runSampleReport: (filename?: string) => Promise<string>;
  clearActiveReport: () => void;
  systemHealth: any;
  user: UserProfile | null;
  loginUser: (identifier: string, password: string) => Promise<UserProfile>;
  registerUser: (payload: {
    full_name: string;
    username: string;
    email: string;
    password: string;
    confirm_password?: string;
    preferred_language: string;
  }) => Promise<UserProfile>;
  updateUserProfile: (updates: { full_name?: string; username?: string }) => Promise<UserProfile>;
  logoutUser: () => Promise<void>;
}

const DEFAULT_SETTINGS: AppSettings = {
  language: 'en',
  graphics_quality: 'high',
  dark_mode: false,
  reduced_motion: false,
  large_text_mode: false,
  save_history_by_default: false,
  mask_patient_info: true,
  ollama_enabled: true,
  ollama_model: 'llama3.2',
  allow_external_translation: false,
  allow_external_voice: true,
  speech_rate: 1.0,
  speech_volume: 1.0,
};

const DEFAULT_STATS: DashboardStats = {
  total_uploaded: 0,
  total_analysed: 0,
  processing_count: 0,
  error_count: 0,
  latest_status: 'idle',
  latest_report_id: null,
};

const VALID_AUDIO_LANGS = new Set<AudioLangCode>([
  'en',
  'kn',
  'hi',
  'te',
  'ta',
  'ml',
  'mr',
  'bn',
  'gu',
  'pa',
]);

const AppContext = createContext<AppContextType | null>(null);

export const AppProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const language: LangCode = 'en';
  const [settings, setSettings] = useState<AppSettings>(DEFAULT_SETTINGS);
  const [audioLanguage, setAudioLanguageState] = useState<AudioLangCode>(() => {
    const saved = localStorage.getItem('amrs_audio_language') as AudioLangCode | null;
    return saved && VALID_AUDIO_LANGS.has(saved) ? saved : 'en';
  });

  const [activeReportId, setActiveReportId] = useState<string | null>(
    () => sessionStorage.getItem('amrs_active_report_id')
  );
  const [activeReport, setActiveReport] = useState<ReportDetail | null>(null);
  const [activeSummary, setActiveSummary] = useState<ReportSummary | null>(null);
  const [translatedMedical, setTranslatedMedical] = useState<TranslatedMedicalPayload | null>(null);
  const [translatingMedical, setTranslatingMedical] = useState<boolean>(false);
  const [translationError, setTranslationError] = useState<string | null>(null);
  const [translationRetryTick, setTranslationRetryTick] = useState<number>(0);
  const translationCacheRef = useRef<Record<string, TranslatedMedicalPayload>>({});
  const translationReqIdRef = useRef<number>(0);
  const [sessionReports, setSessionReports] = useState<{ id: string; display_name: string; file_type: string }[]>([]);
  const [userHistory, setUserHistory] = useState<any[]>([]);
  const [dashboardStats, setDashboardStats] = useState<DashboardStats>(DEFAULT_STATS);
  const [loadingReport, setLoadingReport] = useState(false);
  const [systemHealth, setSystemHealth] = useState<any>(null);
  const [user, setUser] = useState<UserProfile | null>(() => {
    try {
      const saved = localStorage.getItem('amrs_user_profile');
      return saved ? JSON.parse(saved) : null;
    } catch {
      return null;
    }
  });

  const refreshHistory = useCallback(async () => {
    try {
      const data = await api.getHistory('', true, false);
      const reps = (data.reports || []).filter((r: any) => !r.is_sample);
      setUserHistory(reps);
      if (data.stats) {
        setDashboardStats(data.stats);
      } else {
        setDashboardStats({
          total_uploaded: reps.length,
          total_analysed: reps.filter((r: any) => r.status === 'completed').length,
          processing_count: reps.filter((r: any) => r.status === 'processing' || r.status === 'uploaded').length,
          error_count: reps.filter((r: any) => r.status === 'error').length,
          latest_status: reps[0]?.status || 'idle',
          latest_report_id: reps.find((r: any) => r.status === 'completed')?.id || null,
        });
      }
    } catch {
      // ignore offline error
    }
  }, []);

  useEffect(() => {
    api
      .getSettings()
      .then((s) => {
        setSettings(s);
      })
      .catch(() => {});

    api.health().then(setSystemHealth).catch(() => {});
    refreshHistory();

    const token = localStorage.getItem('amrs_auth_token');
    if (token) {
      api
        .getMe()
        .then((res) => {
          setUser(res.user);
          localStorage.setItem('amrs_user_profile', JSON.stringify(res.user));
        })
        .catch(() => {
          localStorage.removeItem('amrs_auth_token');
          localStorage.removeItem('amrs_user_profile');
          setUser(null);
        });
    }
  }, [refreshHistory]);

  // Always keep website UI in English (LTR)
  useEffect(() => {
    const html = document.documentElement;
    html.classList.toggle('dark', settings.dark_mode);
    html.classList.toggle('large-text', settings.large_text_mode);
    html.classList.toggle('reduced-motion', settings.reduced_motion);
    html.setAttribute('dir', 'ltr');
    html.setAttribute('lang', 'en');
  }, [settings.dark_mode, settings.large_text_mode, settings.reduced_motion]);

  const setAudioLanguage = useCallback((lang: AudioLangCode) => {
    const clean = VALID_AUDIO_LANGS.has(lang) ? lang : 'en';
    setAudioLanguageState(clean);
    localStorage.setItem('amrs_audio_language', clean);
  }, []);

  const retryMedicalTranslation = useCallback(() => {
    if (activeReportId) {
      delete translationCacheRef.current[`${activeReportId}:${audioLanguage}`];
    }
    setTranslationRetryTick((n) => n + 1);
  }, [activeReportId, audioLanguage]);

  // Keep written medical report strictly synchronized with selected audioLanguage
  useEffect(() => {
    if (!activeReportId || !activeReport || activeReport.status !== 'completed') {
      setTranslatedMedical(null);
      setTranslatingMedical(false);
      setTranslationError(null);
      return;
    }
    if (audioLanguage === 'en') {
      translationReqIdRef.current++;
      setTranslatedMedical(null);
      setTranslatingMedical(false);
      setTranslationError(null);
      return;
    }

    const cacheKey = `${activeReportId}:${audioLanguage}`;
    const cached = translationCacheRef.current[cacheKey];
    if (cached) {
      translationReqIdRef.current++;
      setTranslatedMedical(cached);
      setTranslatingMedical(false);
      setTranslationError(null);
      return;
    }

    const myReq = ++translationReqIdRef.current;
    setTranslatingMedical(true);
    setTranslationError(null);

    api
      .translateMedicalReport(activeReportId, audioLanguage)
      .then((payload) => {
        if (translationReqIdRef.current !== myReq) return;
        translationCacheRef.current[cacheKey] = payload;
        setTranslatedMedical(payload);
        setTranslatingMedical(false);
      })
      .catch((err: any) => {
        if (translationReqIdRef.current !== myReq) return;
        setTranslatingMedical(false);
        setTranslationError(err?.message || 'Unable to translate written medical report.');
      });
  }, [activeReportId, activeReport, audioLanguage, translationRetryTick]);

  const loadReport = useCallback(
    async (reportId: string) => {
      setLoadingReport(true);
      try {
        const [rep, sum] = await Promise.all([
          api.getReport(reportId),
          api.getSummary(reportId, 'en'),
        ]);
        setActiveReportId(reportId);
        sessionStorage.setItem('amrs_active_report_id', reportId);
        setActiveReport(rep);
        setActiveSummary(sum);
        if (!rep.is_sample) {
          setSessionReports((prev) => {
            const exists = prev.some((x) => x.id === rep.id);
            if (exists) return prev;
            return [{ id: rep.id, display_name: rep.display_name, file_type: rep.file_type }, ...prev].slice(0, 15);
          });
        }
        await refreshHistory();
      } finally {
        setLoadingReport(false);
      }
    },
    [refreshHistory]
  );

  useEffect(() => {
    if (activeReportId && !activeReport) {
      api
        .getReport(activeReportId)
        .then((rep) => {
          if (rep.is_sample) {
            sessionStorage.removeItem('amrs_active_report_id');
            setActiveReportId(null);
            return;
          }
          return loadReport(activeReportId);
        })
        .catch(() => {
          sessionStorage.removeItem('amrs_active_report_id');
          setActiveReportId(null);
        });
    }
  }, [activeReportId, activeReport, loadReport]);

  const updateAppSettings = useCallback(async (updates: Partial<AppSettings>) => {
    const updated = await api.updateSettings(updates);
    setSettings(updated);
  }, []);

  const runSampleReport = useCallback(
    async (filename = 'CBC_Report.pdf') => {
      const res = await api.uploadSample(filename, 'en', settings.save_history_by_default);
      const rid = res.report_id as string;
      for (let i = 0; i < 60; i++) {
        const st = await api.status(rid);
        if (st.status === 'completed') {
          await loadReport(rid);
          return rid;
        }
        if (st.status === 'error' || st.status === 'cancelled') {
          throw new Error(st.error_message || 'Report analysis failed.');
        }
        await new Promise((r) => setTimeout(r, 350));
      }
      throw new Error('Processing timed out.');
    },
    [settings.save_history_by_default, loadReport]
  );

  const clearActiveReport = useCallback(() => {
    sessionStorage.removeItem('amrs_active_report_id');
    setActiveReportId(null);
    setActiveReport(null);
    setActiveSummary(null);
  }, []);

  const deleteHistoryReport = useCallback(
    async (reportId: string) => {
      setUserHistory((prev) => prev.filter((x) => x.id !== reportId));
      setSessionReports((prev) => prev.filter((x) => x.id !== reportId));
      if (activeReportId === reportId) {
        clearActiveReport();
      }
      try {
        await api.deleteHistoryItem(reportId);
      } catch {
        // Ignore already-deleted (404) race condition cleanly
      }
      await refreshHistory();
    },
    [activeReportId, clearActiveReport, refreshHistory]
  );

  const loginUser = useCallback(async (identifier: string, password: string) => {
    const res = await api.login({ identifier, password });
    localStorage.setItem('amrs_auth_token', res.token);
    localStorage.setItem('amrs_user_profile', JSON.stringify(res.user));
    setUser(res.user);
    return res.user;
  }, []);

  const registerUser = useCallback(
    async (payload: {
      full_name: string;
      username: string;
      email: string;
      password: string;
      confirm_password?: string;
      preferred_language: string;
    }) => {
      const res = await api.register(payload);
      localStorage.setItem('amrs_auth_token', res.token);
      localStorage.setItem('amrs_user_profile', JSON.stringify(res.user));
      setUser(res.user);
      return res.user;
    },
    []
  );

  const updateUserProfile = useCallback(
    async (updates: { full_name?: string; username?: string }) => {
      const res = await api.updateProfile(updates);
      localStorage.setItem('amrs_user_profile', JSON.stringify(res.user));
      setUser(res.user);
      return res.user;
    },
    []
  );

  const logoutUser = useCallback(async () => {
    await api.logout().catch(() => {});
    localStorage.removeItem('amrs_auth_token');
    localStorage.removeItem('amrs_user_profile');
    setUser(null);
  }, []);

  const t = useCallback((key: string) => UI_STRINGS.en[key] || key, []);

  return (
    <AppContext.Provider
      value={{
        language,
        audioLanguage,
        setAudioLanguage,
        t,
        settings,
        updateAppSettings,
        activeReportId,
        activeReport,
        activeSummary,
        translatedMedical,
        translatingMedical,
        translationError,
        retryMedicalTranslation,
        sessionReports,
        userHistory,
        dashboardStats,
        refreshHistory,
        deleteHistoryReport,
        loadingReport,
        loadReport,
        runSampleReport,
        clearActiveReport,
        systemHealth,
        user,
        loginUser,
        registerUser,
        updateUserProfile,
        logoutUser,
      }}
    >
      {children}
    </AppContext.Provider>
  );
};

export const useApp = (): AppContextType => {
  const ctx = useContext(AppContext);
  if (!ctx) throw new Error('useApp must be used within AppProvider');
  return ctx;
};
