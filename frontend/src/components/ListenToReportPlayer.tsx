import React, { useEffect, useRef, useState } from 'react';
import {
  Play,
  Pause,
  Square,
  RotateCcw,
  Volume2,
  Loader2,
  AlertTriangle,
  RefreshCw,
  FileText,
  ChevronDown,
  ChevronRight,
  Info,
} from 'lucide-react';
import { AUDIO_LANGUAGES, AudioLangCode } from '../languages/uiStrings';
import { useApp } from '../hooks/AppContext';
import { api, resolveBackendUrl } from '../services/api';

interface GeneratedAudioData {
  audio_available: boolean;
  audio_lang: AudioLangCode;
  language_code: string;
  voice_name: string;
  provider: string;
  audio_url: string;
  duration_seconds: number;
  spoken_text: string;
  word_count: number;
  insufficient_for_50s?: boolean;
  insufficiency_note?: string | null;
}

function formatTime(sec: number): string {
  if (!Number.isFinite(sec) || sec < 0) return '0:00';
  const total = Math.floor(sec);
  const mins = Math.floor(total / 60);
  const secs = total % 60;
  return `${mins}:${secs.toString().padStart(2, '0')}`;
}

const INFLIGHT_AUDIO: Record<string, Promise<GeneratedAudioData>> = {};

export const ListenToReportPlayer: React.FC<{ reportId: string; reportName: string }> = ({
  reportId,
  reportName,
}) => {
  const { audioLanguage, setAudioLanguage } = useApp();

  const [rate, setRate] = useState<number>(0.96);
  const [loading, setLoading] = useState<boolean>(false);
  const [genStage, setGenStage] = useState<string>('Preparing report explanation...');
  const [error, setError] = useState<string | null>(null);
  const [audioCache, setAudioCache] = useState<Record<string, GeneratedAudioData>>({});
  const [showTranscript, setShowTranscript] = useState<boolean>(false);

  // Playback state
  const [playState, setPlayState] = useState<'idle' | 'playing' | 'paused'>('idle');
  const [currentTime, setCurrentTime] = useState<number>(0);
  const [duration, setDuration] = useState<number>(0);

  const audioRef = useRef<HTMLAudioElement | null>(null);
  const reqIdRef = useRef<number>(0);

  const cacheKey = `${reportId}:${audioLanguage}:${rate}`;
  const currentAudio = audioCache[cacheKey] || null;
  const activeMeta = AUDIO_LANGUAGES.find((l) => l.code === audioLanguage) || AUDIO_LANGUAGES[0];

  const stopAudioElement = () => {
    if (audioRef.current) {
      audioRef.current.pause();
      audioRef.current.currentTime = 0;
    }
    setPlayState('idle');
    setCurrentTime(0);
  };

  // Cleanup when unmounting or switching reports
  useEffect(() => {
    return () => {
      if (audioRef.current) {
        audioRef.current.pause();
        audioRef.current = null;
      }
    };
  }, []);

  useEffect(() => {
    stopAudioElement();
    setError(null);
  }, [reportId, audioLanguage, rate]);

  const fetchAudioExplanation = async (targetLang: AudioLangCode, targetRate: number, autoPlay = false) => {
    const key = `${reportId}:${targetLang}:${targetRate}`;
    const existing = audioCache[key];
    if (existing) {
      if (autoPlay) playGeneratedAudio(existing);
      return existing;
    }

    const myReq = ++reqIdRef.current;
    setLoading(true);
    setError(null);
    const label = AUDIO_LANGUAGES.find((l) => l.code === targetLang)?.englishName || targetLang;
    setGenStage(
      targetLang === 'en'
        ? 'Generating English spoken explanation from extracted report...'
        : `Translating report explanation & generating ${label} neural audio...`
    );

    try {
      let prom = INFLIGHT_AUDIO[key];
      if (!prom) {
        prom = api
          .generateAudioExplanation(reportId, {
            lang: targetLang,
            rate: targetRate,
          })
          .finally(() => {
            delete INFLIGHT_AUDIO[key];
          });
        INFLIGHT_AUDIO[key] = prom;
      }
      const res: GeneratedAudioData = await prom;
      if (reqIdRef.current !== myReq) return null;

      if (!res.audio_available || !res.audio_url) {
        throw new Error((res as any).reason || 'Audio generation service failed to produce an audio file.');
      }

      setAudioCache((prev) => ({ ...prev, [key]: res }));
      setDuration(res.duration_seconds || 0);
      setLoading(false);

      if (autoPlay) {
        playGeneratedAudio(res);
      }
      return res;
    } catch (err: any) {
      if (reqIdRef.current !== myReq) return null;
      setLoading(false);
      setError(err?.message || `Unable to generate ${label} audio right now. Please retry.`);
      return null;
    }
  };

  // Automatically prepare English (or currently selected audio language) audio once report loads
  useEffect(() => {
    if (!reportId) return;
    fetchAudioExplanation(audioLanguage, rate, false);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [reportId, audioLanguage, rate]);

  const playGeneratedAudio = (payload: GeneratedAudioData) => {
    if (audioRef.current) {
      audioRef.current.pause();
      audioRef.current = null;
    }
    const audio = new Audio(resolveBackendUrl(payload.audio_url));
    audioRef.current = audio;

    audio.onloadedmetadata = () => {
      if (Number.isFinite(audio.duration) && audio.duration > 0) {
        setDuration(audio.duration);
      }
    };
    audio.ontimeupdate = () => {
      setCurrentTime(audio.currentTime || 0);
      if (Number.isFinite(audio.duration) && audio.duration > 0) {
        setDuration(audio.duration);
      }
    };
    audio.onended = () => {
      setPlayState('idle');
      setCurrentTime(0);
    };
    audio.onerror = () => {
      setPlayState('idle');
      setError('Audio playback failed to load the generated file. Please retry.');
    };

    audio
      .play()
      .then(() => {
        setPlayState('playing');
      })
      .catch(() => {
        // Browser autoplay blocked or device muted -> leave ready at idle
        setPlayState('idle');
      });
  };

  const handlePlay = async () => {
    if (playState === 'paused' && audioRef.current) {
      await audioRef.current.play();
      setPlayState('playing');
      return;
    }
    if (currentAudio) {
      playGeneratedAudio(currentAudio);
      return;
    }
    await fetchAudioExplanation(audioLanguage, rate, true);
  };

  const handlePause = () => {
    if (audioRef.current && playState === 'playing') {
      audioRef.current.pause();
      setPlayState('paused');
    }
  };

  const handleResume = async () => {
    if (audioRef.current && playState === 'paused') {
      await audioRef.current.play();
      setPlayState('playing');
    }
  };

  const handleStop = () => {
    stopAudioElement();
  };

  const handleReplay = async () => {
    stopAudioElement();
    if (currentAudio) {
      playGeneratedAudio(currentAudio);
    } else {
      await fetchAudioExplanation(audioLanguage, rate, true);
    }
  };

  const handleSeek = (e: React.ChangeEvent<HTMLInputElement>) => {
    const val = Number(e.target.value);
    setCurrentTime(val);
    if (audioRef.current) {
      audioRef.current.currentTime = val;
    }
  };

  const totalSec = duration || currentAudio?.duration_seconds || 0;

  return (
    <section
      id="listen-to-report"
      data-testid="listen-to-report-section"
      className="rounded-2xl border border-cyan-500/30 bg-[#041B2E] text-[#F5FAFF] p-5 sm:p-6 space-y-4 shadow-lg"
    >
      {/* Header & 10-Language Selector */}
      <div className="space-y-3.5">
        <div className="flex items-center gap-2.5">
          <div className="p-2 rounded-xl bg-[#0077FF]/25 border border-[#00D9FF]/40 text-[#00D9FF]">
            <Volume2 className="w-5 h-5" />
          </div>
          <div>
            <h3 className="font-heading text-lg font-bold text-[#F5FAFF]">
              Listen to Your Report
            </h3>
            <p className="text-xs text-slate-300">
              Written report remains in English. Select any of the 10 spoken languages for {reportName}.
            </p>
          </div>
        </div>

        {/* 10 Audio Languages Arranged Cleanly in 2 Balanced Rows */}
        <div
          className="grid grid-cols-2 sm:grid-cols-5 gap-2"
          role="group"
          aria-label="Audio Explanation Language"
        >
          {AUDIO_LANGUAGES.map((langOpt) => {
            const selected = audioLanguage === langOpt.code;
            return (
              <button
                key={langOpt.code}
                type="button"
                data-testid={`audio-lang-${langOpt.code}`}
                onClick={() => setAudioLanguage(langOpt.code)}
                className={`px-2.5 py-2 rounded-xl text-xs font-semibold border transition text-center truncate ${
                  selected
                    ? 'bg-[#0077FF] text-white border-[#00D9FF] shadow'
                    : 'bg-white/[0.04] text-slate-200 border-white/15 hover:border-[#00D9FF]/60'
                }`}
              >
                {langOpt.englishName === langOpt.nativeName
                  ? langOpt.englishName
                  : `${langOpt.englishName} (${langOpt.nativeName})`}
              </button>
            );
          })}
        </div>
      </div>

      {/* Generation Progress */}
      {loading && (
        <div className="p-4 rounded-xl bg-white/[0.04] border border-[#00D9FF]/30 flex items-center gap-3 text-xs text-slate-200">
          <Loader2 className="w-4 h-4 text-[#00D9FF] animate-spin shrink-0" />
          <div className="space-y-1 flex-1">
            <div className="font-semibold text-[#00D9FF]">{genStage}</div>
            <div className="w-full h-1.5 rounded-full bg-white/10 overflow-hidden">
              <div className="h-full w-2/3 bg-gradient-to-r from-[#0077FF] to-[#00D9FF] animate-pulse" />
            </div>
          </div>
        </div>
      )}

      {/* Honest Error + Retry */}
      {error && !loading && (
        <div className="p-4 rounded-xl bg-red-500/15 border border-red-400/40 text-xs text-red-100 flex flex-wrap items-center justify-between gap-3">
          <div className="flex items-start gap-2">
            <AlertTriangle className="w-4 h-4 text-red-300 shrink-0 mt-0.5" />
            <span>{error}</span>
          </div>
          <button
            type="button"
            onClick={() => {
              const key = `${reportId}:${audioLanguage}:${rate}`;
              delete INFLIGHT_AUDIO[key];
              setAudioCache((prev) => {
                const copy = { ...prev };
                delete copy[key];
                return copy;
              });
              fetchAudioExplanation(audioLanguage, rate, false);
            }}
            className="px-3 py-1.5 rounded-lg bg-red-500 text-white font-semibold flex items-center gap-1.5 hover:brightness-110"
          >
            <RefreshCw className="w-3.5 h-3.5" />
            <span>Retry Audio</span>
          </button>
        </div>
      )}

      {/* Honest Insufficiency Notice (when report lacks content for 50s explanation) */}
      {currentAudio?.insufficient_for_50s && currentAudio.insufficiency_note && (
        <div className="p-3 rounded-xl bg-amber-500/15 border border-amber-400/35 text-xs text-amber-100 flex items-start gap-2">
          <Info className="w-4 h-4 text-amber-300 shrink-0 mt-0.5" />
          <span>{currentAudio.insufficiency_note}</span>
        </div>
      )}

      {/* Audio Player Controls */}
      {!loading && currentAudio && (
        <div className="rounded-xl bg-white/[0.04] border border-white/10 p-4 space-y-3.5">
          {/* Selected Language & Voice Meta */}
          <div className="flex flex-wrap items-center justify-between gap-2 text-xs text-slate-300">
            <div className="flex items-center gap-2">
              <span className="px-2.5 py-0.5 rounded-full bg-[#00D9FF]/15 text-[#00D9FF] font-semibold">
                Audio Language: {activeMeta.englishName}
              </span>
              <span className="opacity-80">Voice: {currentAudio.voice_name}</span>
            </div>
            <div className="flex items-center gap-2">
              <label className="text-[11px] opacity-80">Speed:</label>
              <select
                value={rate}
                onChange={(e) => setRate(Number(e.target.value))}
                className="px-2 py-1 rounded-lg bg-[#031525] border border-white/20 text-xs text-white"
                aria-label="Audio Playback Speed"
              >
                <option value={0.85}>0.85x Calm</option>
                <option value={0.96}>0.96x Natural</option>
                <option value={1.0}>1.0x Standard</option>
                <option value={1.12}>1.12x Brisk</option>
              </select>
            </div>
          </div>

          {/* Progress Bar + Time Readout */}
          <div className="space-y-1.5">
            <input
              type="range"
              min={0}
              max={Math.max(1, totalSec)}
              step={0.1}
              value={Math.min(currentTime, Math.max(1, totalSec))}
              onChange={handleSeek}
              aria-label="Audio Playback Progress"
              className="w-full accent-[#00D9FF] cursor-pointer h-1.5 bg-white/15 rounded-lg"
            />
            <div className="flex justify-between text-[11px] font-mono text-slate-300">
              <span data-testid="audio-current-time">{formatTime(currentTime)}</span>
              <span data-testid="audio-total-duration">{formatTime(totalSec)}</span>
            </div>
          </div>

          {/* Transport Buttons: Play, Pause, Resume, Stop, Replay */}
          <div className="flex flex-wrap items-center justify-between gap-2 pt-1">
            <div className="flex flex-wrap items-center gap-2">
              {playState === 'idle' && (
                <button
                  type="button"
                  onClick={handlePlay}
                  data-testid="audio-play-btn"
                  className="px-4 py-2 rounded-xl bg-[#0077FF] text-white text-xs font-semibold flex items-center gap-1.5 hover:brightness-110 transition"
                >
                  <Play className="w-3.5 h-3.5" />
                  <span>Play</span>
                </button>
              )}

              {playState === 'playing' && (
                <button
                  type="button"
                  onClick={handlePause}
                  data-testid="audio-pause-btn"
                  className="px-4 py-2 rounded-xl bg-amber-500 text-white text-xs font-semibold flex items-center gap-1.5 hover:brightness-110 transition"
                >
                  <Pause className="w-3.5 h-3.5" />
                  <span>Pause</span>
                </button>
              )}

              {playState === 'paused' && (
                <button
                  type="button"
                  onClick={handleResume}
                  data-testid="audio-resume-btn"
                  className="px-4 py-2 rounded-xl bg-emerald-600 text-white text-xs font-semibold flex items-center gap-1.5 hover:brightness-110 transition"
                >
                  <Play className="w-3.5 h-3.5" />
                  <span>Resume</span>
                </button>
              )}

              <button
                type="button"
                onClick={handleStop}
                disabled={playState === 'idle'}
                data-testid="audio-stop-btn"
                className="px-3 py-2 rounded-xl border border-white/20 text-xs font-semibold flex items-center gap-1.5 hover:bg-white/10 disabled:opacity-40 transition"
              >
                <Square className="w-3.5 h-3.5" />
                <span>Stop</span>
              </button>

              <button
                type="button"
                onClick={handleReplay}
                data-testid="audio-replay-btn"
                className="px-3 py-2 rounded-xl border border-white/20 text-xs font-semibold flex items-center gap-1.5 hover:bg-white/10 transition"
              >
                <RotateCcw className="w-3.5 h-3.5" />
                <span>Replay</span>
              </button>
            </div>

            <button
              type="button"
              onClick={() => setShowTranscript((s) => !s)}
              className="text-xs font-semibold text-[#00D9FF] hover:underline flex items-center gap-1"
            >
              <FileText className="w-3.5 h-3.5" />
              <span>{showTranscript ? 'Hide Spoken Script' : 'Show Spoken Script'}</span>
              {showTranscript ? <ChevronDown className="w-3.5 h-3.5" /> : <ChevronRight className="w-3.5 h-3.5" />}
            </button>
          </div>

          {showTranscript && (
            <div className="mt-2 p-3.5 rounded-xl bg-[#031525] border border-white/10 text-xs leading-relaxed text-slate-200 max-h-48 overflow-y-auto">
              {currentAudio.spoken_text}
            </div>
          )}
        </div>
      )}
    </section>
  );
};

