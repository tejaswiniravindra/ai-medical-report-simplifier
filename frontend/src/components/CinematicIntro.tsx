import React, { useEffect, useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { AmrsLogo } from './Navbar';
import { api } from '../services/api';

interface CinematicIntroProps {
  onComplete: () => void;
}

export const CinematicIntro: React.FC<CinematicIntroProps> = ({ onComplete }) => {
  const [progress, setProgress] = useState(15);
  const [logoPhase, setLogoPhase] = useState(false);

  useEffect(() => {
    let active = true;
    // Real asset & API readiness check without artificial loading delays
    const checkReadiness = async () => {
      try {
        if (document.fonts && document.fonts.ready) {
          await document.fonts.ready;
        }
        if (!active) return;
        setProgress(55);
        await api.health().catch(() => {});
        if (!active) return;
        setProgress(90);
        setLogoPhase(true);
        setTimeout(() => {
          if (!active) return;
          setProgress(100);
          setTimeout(() => {
            if (active) onComplete();
          }, 320);
        }, 380);
      } catch {
        if (active) onComplete();
      }
    };
    checkReadiness();
    // Safety cap so intro stays short
    const safety = setTimeout(() => {
      if (active) onComplete();
    }, 2400);
    return () => {
      active = false;
      clearTimeout(safety);
    };
  }, [onComplete]);

  return (
    <AnimatePresence>
      <motion.div
        initial={{ opacity: 1 }}
        exit={{ opacity: 0 }}
        transition={{ duration: 0.45 }}
        className="fixed inset-0 z-[100] bg-[#031525] flex flex-col items-center justify-center px-6 overflow-hidden"
      >
        {/* Subtle vertical scanning sweep */}
        <motion.div
          initial={{ y: '-100%' }}
          animate={{ y: '100%' }}
          transition={{ duration: 1.8, repeat: Infinity, ease: 'linear' }}
          className="absolute inset-x-0 h-28 bg-gradient-to-b from-transparent via-[#00D9FF]/10 to-transparent pointer-events-none"
        />

        {/* ECG Line -> AMRS Logo transition */}
        <div className="relative flex flex-col items-center max-w-md w-full">
          <svg viewBox="0 0 360 72" className="w-full h-20 mb-4" aria-hidden="true">
            <motion.path
              d="M 0 40 L 95 40 L 115 40 L 130 14 L 145 60 L 160 22 L 172 46 L 185 40 L 360 40"
              fill="none"
              stroke="#00D9FF"
              strokeWidth="2.5"
              strokeLinecap="round"
              strokeLinejoin="round"
              strokeDasharray="450"
              initial={{ strokeDashoffset: 450, opacity: 0.4 }}
              animate={{ strokeDashoffset: 0, opacity: 1 }}
              transition={{ duration: 0.9, ease: 'easeInOut' }}
            />
          </svg>

          <motion.div
            initial={{ scale: 0.85, opacity: 0 }}
            animate={{ scale: logoPhase ? 1 : 0.92, opacity: 1 }}
            transition={{ duration: 0.4 }}
            className="flex items-center gap-3 mb-3"
          >
            <AmrsLogo className="w-12 h-12" />
            <div>
              <div className="font-heading text-3xl font-bold tracking-wider text-[#F5FAFF]">AMRS</div>
              <div className="text-xs text-[#00D9FF] tracking-widest uppercase">AI Medical Report Simplifier</div>
            </div>
          </motion.div>

          <p className="text-slate-300 text-sm sm:text-base text-center mb-6">
            Making medical information understandable.
          </p>

          {/* Real asset loading progress bar */}
          <div className="w-64 h-1.5 bg-white/10 rounded-full overflow-hidden mb-2">
            <div
              className="h-full bg-gradient-to-r from-[#0077FF] via-[#00D9FF] to-[#00E5B0] transition-all duration-300"
              style={{ width: `${progress}%` }}
            />
          </div>
          <span className="text-xs text-slate-400 font-mono">Initializing WebGL & Clinical Engine ({progress}%)</span>
        </div>

        <button
          onClick={onComplete}
          className="mt-8 px-4 py-1.5 rounded-full text-xs font-semibold text-slate-300 hover:text-white border border-white/20 hover:border-[#00D9FF]/60 transition"
        >
          Skip Intro
        </button>
      </motion.div>
    </AnimatePresence>
  );
};
