import React, { useEffect, useMemo, useRef, useState } from 'react';
import {
  Play,
  Pause,
  Square,
  RotateCcw,
  SkipBack,
  SkipForward,
  Volume2,
  AlertCircle,
  CheckCircle2,
  Loader2,
  Sparkles,
  ShieldCheck,
} from 'lucide-react';
import { useApp } from '../hooks/AppContext';
import { api, resolveBackendUrl } from '../services/api';
import { AudioLangCode } from '../languages/uiStrings';

const LANG_TO_LOCALE: Record<AudioLangCode, string> = {
  en: 'en-IN',
  kn: 'kn-IN',
  hi: 'hi-IN',
  te: 'te-IN',
  ta: 'ta-IN',
  ml: 'ml-IN',
  mr: 'mr-IN',
  bn: 'bn-IN',
  gu: 'gu-IN',
  pa: 'pa-IN',
};

export const VoiceAssistant: React.FC<{
  customText?: string | null;
  onClearCustomText?: () => void;
}> = ({ customText, onClearCustomText }) => {
  const { activeSummary, audioLanguage: language, setAudioLanguage: setLanguage, settings, updateAppSettings } = useApp();
  const [browserVoices, setBrowserVoices] = useState<SpeechSynthesisVoice[]>([]);
  const [ttsStatus, setTtsStatus] = useState<any>(null);
  const [selectedVoiceId, setSelectedVoiceId] = useState<string>('');
  const [rate, setRate] = useState(settings.speech_rate || 1.0);
  const [volume, setVolume] = useState(settings.speech_volume || 1.0);

  const [isPlaying, setIsPlaying] = useState(false);
  const [isPaused, setIsPaused] = useState(false);
  const [isLoadingAudio, setIsLoadingAudio] = useState(false);
  const [currentIdx, setCurrentIdx] = useState(0);
  const [activeSentenceIdx, setActiveSentenceIdx] = useState(0);
  const [statusNotice, setStatusNotice] = useState<string | null>(null);
  const [audioProgress, setAudioProgress] = useState({ current: 0, duration: 0 });
  const [waveBars, setWaveBars] = useState<number[]>(Array(28).fill(14));

  const audioRef = useRef<HTMLAudioElement | null>(null);
  const playAllModeRef = useRef(false);

  const refreshVoiceStatus = () => {
    api.voiceStatus().then(setTtsStatus).catch(() => {});
  };

  useEffect(() => {
    refreshVoiceStatus();
    const loadVoices = () => {
      if ('speechSynthesis' in window) {
        setBrowserVoices(window.speechSynthesis.getVoices());
      }
    };
    loadVoices();
    if ('speechSynthesis' in window) {
      window.speechSynthesis.onvoiceschanged = loadVoices;
    }
    return () => {
      if ('speechSynthesis' in window) window.speechSynthesis.cancel();
      if (audioRef.current) {
        audioRef.current.pause();
        audioRef.current = null;
      }
    };
  }, [settings.allow_external_voice]);

  const sections = useMemo(() => {
    if (customText) {
      return [{ title: 'Selected Explanation', text: customText }];
    }
    if (!activeSummary) return [];
    const list = [
      {
        title: language === 'kn' ? 'ಸಾರಾಂಶ (Overview)' : language === 'hi' ? 'सारांश (Overview)' : 'Overview',
        text: activeSummary.overview,
      },
      {
        title:
          language === 'kn'
            ? 'ತೀರ್ಮಾನ (Conclusion)'
            : language === 'hi'
            ? 'निष्कर्ष (Conclusion)'
            : 'Conclusion',
        text: activeSummary.conclusion_explanation,
      },
    ];
    if (activeSummary.key_findings?.length) {
      list.push({
        title:
          language === 'kn'
            ? 'ಪ್ರಮುಖ ಅಂಶಗಳು (Key Findings)'
            : language === 'hi'
            ? 'प्रमुख निष्कर्ष (Key Findings)'
            : 'Key Findings',
        text: activeSummary.key_findings.join(' '),
      });
    }
    if (activeSummary.questions_for_doctor?.length) {
      list.push({
        title:
          language === 'kn'
            ? 'ವೈದ್ಯರನ್ನು ಕೇಳಬೇಕಾದ ಪ್ರಶ್ನೆಗಳು'
            : language === 'hi'
            ? 'डॉक्टर से पूछने के लिए प्रश्न'
            : 'Questions for Your Doctor',
        text: activeSummary.questions_for_doctor.join(' '),
      });
    }
    return list.filter((s) => s.text && s.text.trim().length > 0);
  }, [activeSummary, customText, language]);

  const targetLocale = LANG_TO_LOCALE[language];

  const matchingBrowserVoices = useMemo(() => {
    const prefix = targetLocale.split('-')[0].toLowerCase();
    return browserVoices.filter((v) => v.lang.toLowerCase().startsWith(prefix));
  }, [browserVoices, targetLocale]);

  const neuralVoicesForLang = useMemo(() => {
    return ttsStatus?.neural_voices?.[language] || [];
  }, [ttsStatus, language]);

  const hasLocalBackendVoice = useMemo(() => {
    return Boolean((ttsStatus?.voices || []).some((v: any) => v.lang === targetLocale));
  }, [ttsStatus, targetLocale]);

  const voiceAvailable =
    matchingBrowserVoices.length > 0 ||
    hasLocalBackendVoice ||
    (settings.allow_external_voice && Boolean(ttsStatus?.neural_engine_available));

  // Stop audio cleanly whenever language changes from any selector (Navbar, TopBar, or VoiceAssistant)
  useEffect(() => {
    stopPlayback();
    setCurrentIdx(0);
    setStatusNotice(null);
  }, [language]);

  // Reset selected voice when language changes
  useEffect(() => {
    if (settings.allow_external_voice && neuralVoicesForLang.length > 0) {
      setSelectedVoiceId(neuralVoicesForLang[0].id);
    } else if (matchingBrowserVoices.length > 0) {
      setSelectedVoiceId(`browser:${matchingBrowserVoices[0].voiceURI}`);
    } else {
      setSelectedVoiceId('');
    }
  }, [language, settings.allow_external_voice, neuralVoicesForLang, matchingBrowserVoices]);

  // Animate waveform strictly while playing and not paused
  useEffect(() => {
    if (!isPlaying || isPaused) {
      setWaveBars(Array(28).fill(14));
      return;
    }
    const timer = setInterval(() => {
      setWaveBars(Array.from({ length: 28 }, (_, i) => Math.floor(20 + Math.abs(Math.sin(Date.now() * 0.008 + i * 0.6)) * 75)));
    }, 95);
    return () => clearInterval(timer);
  }, [isPlaying, isPaused]);

  const stopPlayback = () => {
    playAllModeRef.current = false;
    if ('speechSynthesis' in window) window.speechSynthesis.cancel();
    if (audioRef.current) {
      audioRef.current.pause();
      audioRef.current.currentTime = 0;
      audioRef.current = null;
    }
    setIsPlaying(false);
    setIsPaused(false);
    setIsLoadingAudio(false);
    setAudioProgress({ current: 0, duration: 0 });
    setActiveSentenceIdx(0);
  };

  const splitSentences = (txt: string) =>
    txt
      .split(/(?<=[.!?।])\s+/)
      .map((s) => s.trim())
      .filter(Boolean);

  const playSection = async (idx: number, continueAfter = true, forceExternalConsent = false) => {
    if (!sections[idx]) return;
    stopPlayback();
    playAllModeRef.current = continueAfter;
    setCurrentIdx(idx);
    setStatusNotice(null);

    const effectiveConsent = forceExternalConsent || settings.allow_external_voice;
    const text = sections[idx].text;
    const sentences = splitSentences(text);

    const canUseNeural = effectiveConsent && Boolean(ttsStatus?.neural_engine_available);
    const canUseBrowser = matchingBrowserVoices.length > 0 && 'speechSynthesis' in window;
    const canUseOfflineSapi = hasLocalBackendVoice;

    if (!canUseNeural && !canUseBrowser && !canUseOfflineSapi) {
      setStatusNotice(
        `No offline ${targetLocale} voice is installed on your Windows system. Click "Enable Kannada / Hindi / English Neural Voice" above to listen.`
      );
      return;
    }

    // Prefer Neural TTS or Local Backend Audio when selected or when browser lacks Kannada/Hindi
    const preferBackendAudio =
      canUseNeural &&
      (!selectedVoiceId.startsWith('browser:') || language === 'kn' || language === 'hi' || !canUseBrowser);

    if (preferBackendAudio || (!canUseBrowser && canUseOfflineSapi)) {
      setIsLoadingAudio(true);
      try {
        const res = await api.synthesizeVoice(
          text,
          language,
          rate,
          volume,
          selectedVoiceId.startsWith('browser:') ? undefined : selectedVoiceId
        );
        if (res.audio_available && res.audio_url) {
          const audio = new Audio(resolveBackendUrl(res.audio_url));
          audio.volume = volume;
          audioRef.current = audio;

          audio.ontimeupdate = () => {
            const dur = audio.duration || 0;
            const cur = audio.currentTime || 0;
            setAudioProgress({ current: cur, duration: dur });
            if (dur > 0 && sentences.length > 1) {
              const sIdx = Math.min(sentences.length - 1, Math.floor((cur / dur) * sentences.length));
              setActiveSentenceIdx(sIdx);
            }
          };

          audio.onended = () => {
            if (playAllModeRef.current && idx + 1 < sections.length) {
              playSection(idx + 1, true, effectiveConsent);
            } else {
              setIsPlaying(false);
              setIsPaused(false);
              setActiveSentenceIdx(0);
            }
          };

          audio.onerror = () => {
            setIsPlaying(false);
            setIsLoadingAudio(false);
            setStatusNotice('Audio playback error occurred. Please retry.');
          };

          await audio.play();
          setIsLoadingAudio(false);
          setIsPlaying(true);
          setIsPaused(false);
          return;
        } else {
          setIsLoadingAudio(false);
          if (!canUseBrowser) {
            setStatusNotice(res.reason || `Voice unavailable for ${targetLocale}.`);
            return;
          }
        }
      } catch (err: any) {
        setIsLoadingAudio(false);
        if (!canUseBrowser) {
          setStatusNotice(err?.message || 'Voice synthesis failed.');
          return;
        }
      }
    }

    // Browser Web Speech API fallback (for offline English or when browser voice explicitly selected)
    if (canUseBrowser) {
      const utter = new SpeechSynthesisUtterance(text);
      const browserUri = selectedVoiceId.replace(/^browser:/, '');
      const chosen =
        matchingBrowserVoices.find((v) => v.voiceURI === browserUri) || matchingBrowserVoices[0];
      utter.voice = chosen;
      utter.lang = chosen.lang;
      utter.rate = rate;
      utter.volume = volume;
      utter.onstart = () => {
        setIsPlaying(true);
        setIsPaused(false);
      };
      utter.onend = () => {
        if (playAllModeRef.current && idx + 1 < sections.length) {
          playSection(idx + 1, true, effectiveConsent);
        } else {
          setIsPlaying(false);
          setIsPaused(false);
        }
      };
      utter.onerror = () => {
        setIsPlaying(false);
      };
      // Small delay prevents Chromium's speechSynthesis cancel+speak race condition
      setTimeout(() => {
        window.speechSynthesis.speak(utter);
      }, 60);
    }
  };

  const togglePause = () => {
    if (audioRef.current) {
      if (isPaused) {
        audioRef.current.play();
        setIsPaused(false);
      } else {
        audioRef.current.pause();
        setIsPaused(true);
      }
      return;
    }
    if ('speechSynthesis' in window && window.speechSynthesis.speaking) {
      if (isPaused) {
        window.speechSynthesis.resume();
        setIsPaused(false);
      } else {
        window.speechSynthesis.pause();
        setIsPaused(true);
      }
    }
  };

  const enableNeuralVoiceAndPlay = async () => {
    await updateAppSettings({ allow_external_voice: true });
    const st = await api.voiceStatus().catch(() => null);
    if (st) setTtsStatus(st);
    setStatusNotice(null);
    if (sections.length > 0) {
      await playSection(currentIdx, true, true);
    }
  };

  const fmtTime = (sec: number) => {
    if (!sec || !Number.isFinite(sec)) return '0:00';
    const m = Math.floor(sec / 60);
    const s = Math.floor(sec % 60);
    return `${m}:${s < 10 ? '0' : ''}${s}`;
  };

  return (
    <div className="bg-white dark:bg-[#071E34] rounded-2xl border border-slate-200 dark:border-cyan/20 p-5 space-y-5">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div>
          <h3 className="font-heading text-lg font-bold flex items-center gap-2">
            <Volume2 className="w-5 h-5 text-[#0066FF] dark:text-cyan" />
            <span>Voice Explanation Assistant ({targetLocale})</span>
          </h3>
          <p className="text-xs text-[#627D98] dark:text-slate-400">
            Supports English, Kannada (ಕನ್ನಡ), and Hindi (हिन्दी) report reading.
          </p>
        </div>

        <div className="flex flex-wrap items-center gap-2">
          {customText && onClearCustomText && (
            <button
              onClick={() => {
                stopPlayback();
                onClearCustomText();
              }}
              className="px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-100 dark:bg-white/10"
            >
              Back to Complete Report
            </button>
          )}
          <div className="flex gap-1.5">
            {(['en', 'kn', 'hi', 'te'] as AudioLangCode[]).map((code) => (
              <button
                key={code}
                onClick={() => {
                  stopPlayback();
                  setCurrentIdx(0);
                  setLanguage(code);
                }}
                className={`px-3 py-1.5 rounded-lg text-xs font-semibold border transition ${
                  language === code
                    ? 'bg-[#0066FF] text-white border-[#0066FF]'
                    : 'border-slate-200 dark:border-white/15 hover:bg-slate-50 dark:hover:bg-white/5'
                }`}
              >
                {code === 'en' ? 'English' : code === 'kn' ? 'ಕನ್ನಡ' : code === 'hi' ? 'हिन्दी' : 'తెలుగు'}
              </button>
            ))}
          </div>
        </div>
      </div>

      {/* Consent & Voice Availability Banner */}
      {!settings.allow_external_voice ? (
        <div className="p-3.5 rounded-xl bg-blue-50 dark:bg-cyan/10 border border-blue-200 dark:border-cyan/25 flex flex-wrap items-center justify-between gap-3 text-xs">
          <div className="flex items-start gap-2 text-[#102A43] dark:text-slate-200 max-w-xl">
            <ShieldCheck className="w-4 h-4 text-[#0066FF] dark:text-cyan shrink-0 mt-0.5" />
            <span>
              Windows does not have offline Kannada or Hindi speech packs installed. Grant one-click consent to use neural{' '}
              <b>English, Kannada (Sapna), and Hindi (Swara)</b> voices (patient identifiers remain masked).
            </span>
          </div>
          <button
            onClick={enableNeuralVoiceAndPlay}
            className="px-4 py-2 rounded-xl bg-[#0066FF] text-white font-semibold flex items-center gap-1.5 hover:brightness-110 shrink-0"
          >
            <Sparkles className="w-3.5 h-3.5" />
            <span>Enable Kannada / Hindi / English Voice</span>
          </button>
        </div>
      ) : (
        <div className="p-3 rounded-xl text-xs flex items-center justify-between gap-2 bg-emerald-50 dark:bg-emerald-900/20 text-emerald-800 dark:text-emerald-200 border border-emerald-200 dark:border-emerald-700/40">
          <div className="flex items-center gap-2">
            <CheckCircle2 className="w-4 h-4 shrink-0" />
            <span>
              Neural + Local voices ready for <b>{targetLocale}</b>. Click Read Complete Report or any section below.
            </span>
          </div>
          <button
            onClick={() => updateAppSettings({ allow_external_voice: false })}
            className="underline text-[11px] opacity-80 hover:opacity-100"
          >
            Switch to Offline-Only
          </button>
        </div>
      )}

      {statusNotice && (
        <div className="p-3 rounded-xl bg-amber-50 dark:bg-amber-900/20 border border-amber-200 text-xs text-amber-800 dark:text-amber-200 flex items-center gap-2">
          <AlertCircle className="w-4 h-4 shrink-0" />
          <span>{statusNotice}</span>
        </div>
      )}

      {/* Waveform Visualizer & Progress */}
      <div className="bg-[#031525] rounded-xl p-4 space-y-2">
        <div className="h-14 flex items-center justify-center gap-1.5">
          {waveBars.map((h, i) => (
            <div
              key={i}
              className="w-1.5 rounded-full bg-gradient-to-t from-[#0077FF] via-[#00D9FF] to-[#00E5B0] transition-all duration-100"
              style={{ height: `${h}%` }}
            />
          ))}
        </div>
        {audioProgress.duration > 0 && (
          <div className="flex items-center gap-2 text-[11px] text-slate-300 font-mono">
            <span>{fmtTime(audioProgress.current)}</span>
            <div className="flex-1 h-1.5 bg-white/15 rounded-full overflow-hidden">
              <div
                className="h-full bg-[#00D9FF]"
                style={{ width: `${(audioProgress.current / audioProgress.duration) * 100}%` }}
              />
            </div>
            <span>{fmtTime(audioProgress.duration)}</span>
          </div>
        )}
      </div>

      {/* Playback Controls */}
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div className="flex flex-wrap items-center gap-2">
          <button
            onClick={() => playSection(Math.max(0, currentIdx - 1), true)}
            disabled={currentIdx === 0 || sections.length === 0 || isLoadingAudio}
            className="p-2 rounded-lg border border-slate-200 dark:border-white/15 disabled:opacity-40"
            title="Previous Section"
          >
            <SkipBack className="w-4 h-4" />
          </button>

          {!isPlaying ? (
            <button
              onClick={() => playSection(currentIdx, true)}
              disabled={sections.length === 0 || isLoadingAudio}
              className="px-4 py-2 rounded-xl bg-[#0066FF] text-white text-sm font-semibold flex items-center gap-1.5 disabled:opacity-50"
            >
              {isLoadingAudio ? <Loader2 className="w-4 h-4 animate-spin" /> : <Play className="w-4 h-4" />}
              <span>{isLoadingAudio ? 'Preparing Audio...' : 'Read Complete Report'}</span>
            </button>
          ) : (
            <button
              onClick={togglePause}
              className="px-4 py-2 rounded-xl bg-[#0066FF] text-white text-sm font-semibold flex items-center gap-1.5"
            >
              {isPaused ? <Play className="w-4 h-4" /> : <Pause className="w-4 h-4" />}
              <span>{isPaused ? 'Resume' : 'Pause'}</span>
            </button>
          )}

          <button
            onClick={stopPlayback}
            className="p-2 rounded-lg border border-slate-200 dark:border-white/15"
            title="Stop"
          >
            <Square className="w-4 h-4" />
          </button>
          <button
            onClick={() => playSection(currentIdx, false)}
            disabled={sections.length === 0 || isLoadingAudio}
            className="p-2 rounded-lg border border-slate-200 dark:border-white/15"
            title="Replay Current Section"
          >
            <RotateCcw className="w-4 h-4" />
          </button>
          <button
            onClick={() => playSection(Math.min(sections.length - 1, currentIdx + 1), true)}
            disabled={currentIdx >= sections.length - 1 || isLoadingAudio}
            className="p-2 rounded-lg border border-slate-200 dark:border-white/15 disabled:opacity-40"
            title="Next Section"
          >
            <SkipForward className="w-4 h-4" />
          </button>
        </div>

        {/* Speed, Volume & Voice Selection */}
        <div className="flex flex-wrap items-center gap-3 text-xs">
          <label className="flex items-center gap-1.5">
            <span>Speed ({rate}x)</span>
            <input
              type="range"
              min="0.7"
              max="1.5"
              step="0.1"
              value={rate}
              onChange={(e) => {
                const v = parseFloat(e.target.value);
                setRate(v);
                updateAppSettings({ speech_rate: v }).catch(() => {});
              }}
            />
          </label>
          <label className="flex items-center gap-1.5">
            <span>Vol</span>
            <input
              type="range"
              min="0"
              max="1"
              step="0.1"
              value={volume}
              onChange={(e) => {
                const v = parseFloat(e.target.value);
                setVolume(v);
                if (audioRef.current) audioRef.current.volume = v;
                updateAppSettings({ speech_volume: v }).catch(() => {});
              }}
            />
          </label>

          <select
            value={selectedVoiceId}
            onChange={(e) => setSelectedVoiceId(e.target.value)}
            className="px-2.5 py-1.5 rounded-lg border border-slate-200 dark:border-white/15 bg-transparent max-w-[210px]"
            aria-label="Select Voice"
          >
            {settings.allow_external_voice &&
              neuralVoicesForLang.map((nv: any) => (
                <option key={nv.id} value={nv.id} className="text-slate-900">
                  ★ {nv.name}
                </option>
              ))}
            {matchingBrowserVoices.map((v) => (
              <option key={v.voiceURI} value={`browser:${v.voiceURI}`} className="text-slate-900">
                Browser: {v.name}
              </option>
            ))}
            {!voiceAvailable && <option value="">No voice selected</option>}
          </select>
        </div>
      </div>

      {/* Sections with Active Sentence Highlighting */}
      <div className="space-y-2.5 max-h-80 overflow-y-auto pr-1">
        {sections.map((sec, idx) => {
          const isActiveSection = currentIdx === idx && isPlaying;
          const sentences = splitSentences(sec.text);
          return (
            <div
              key={sec.title}
              onClick={() => playSection(idx, true)}
              className={`p-3.5 rounded-xl border cursor-pointer transition ${
                isActiveSection
                  ? 'border-[#0066FF] bg-blue-50/80 dark:bg-cyan/15 shadow-sm'
                  : 'border-slate-200 dark:border-white/10 hover:border-blue-300'
              }`}
            >
              <div className="flex items-center justify-between mb-1">
                <span className="text-xs font-bold text-[#0066FF] dark:text-cyan">{sec.title}</span>
                <span className="text-[10px] text-[#627D98]">Click to play</span>
              </div>
              <p className="text-sm leading-relaxed">
                {isActiveSection
                  ? sentences.map((s, si) => (
                      <span
                        key={si}
                        className={
                          si === activeSentenceIdx
                            ? 'bg-[#00D9FF]/25 dark:bg-[#00D9FF]/30 px-1 rounded font-medium'
                            : 'opacity-80'
                        }
                      >
                        {s}{' '}
                      </span>
                    ))
                  : sec.text}
              </p>
            </div>
          );
        })}
      </div>
    </div>
  );
};
