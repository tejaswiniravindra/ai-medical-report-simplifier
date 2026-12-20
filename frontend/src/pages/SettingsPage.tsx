import React from 'react';
import { Settings as SettingsIcon, Shield, Cpu, Monitor, CheckCircle2, XCircle } from 'lucide-react';
import { Navbar } from '../components/Navbar';
import { useApp } from '../hooks/AppContext';
import { LangCode } from '../languages/uiStrings';

export const SettingsModule: React.FC<{ embedded?: boolean }> = ({ embedded = false }) => {
  const { settings, updateAppSettings, systemHealth } = useApp();

  const content = (
    <div className="space-y-5">
      <div className="bg-white dark:bg-[#071E34] rounded-2xl border border-slate-200 dark:border-cyan/20 p-6 space-y-5">
        <h2 className="font-heading text-xl font-bold flex items-center gap-2">
          <SettingsIcon className="w-5 h-5 text-[#0066FF] dark:text-cyan" />
          <span>Application, Graphics & Privacy Settings</span>
        </h2>

        <div className="grid md:grid-cols-2 gap-5">
          {/* Performance & Accessibility */}
          <div className="space-y-3 p-4 rounded-xl bg-slate-50 dark:bg-white/5 border border-slate-200 dark:border-white/10">
            <div className="text-xs font-bold uppercase tracking-wider text-[#0066FF] dark:text-cyan flex items-center gap-1.5">
              <Monitor className="w-4 h-4" /> Graphics & Accessibility
            </div>
            <div>
              <label className="block text-xs font-semibold mb-1">3D Graphics Quality</label>
              <select
                value={settings.graphics_quality}
                onChange={(e) => updateAppSettings({ graphics_quality: e.target.value as any })}
                className="w-full px-3 py-2 rounded-lg border border-slate-200 dark:border-white/15 bg-white dark:bg-[#031525] text-sm"
              >
                <option value="high">High (Bloom + Full Particles + 3D)</option>
                <option value="medium">Medium (Balanced for Laptops)</option>
                <option value="low">Low (2D Fallback / Battery Saver)</option>
              </select>
            </div>
            <div>
              <label className="block text-xs font-semibold mb-1">Default Language</label>
              <select
                value={settings.language}
                onChange={(e) => updateAppSettings({ language: e.target.value as LangCode })}
                className="w-full px-3 py-2 rounded-lg border border-slate-200 dark:border-white/15 bg-white dark:bg-[#031525] text-sm"
              >
                <option value="en">English</option>
                <option value="kn">ಕನ್ನಡ (Kannada)</option>
                <option value="hi">हिन्दी (Hindi)</option>
              </select>
            </div>
            <label className="flex items-center justify-between text-sm pt-1 cursor-pointer">
              <span>Dark Mode</span>
              <input
                type="checkbox"
                checked={settings.dark_mode}
                onChange={(e) => updateAppSettings({ dark_mode: e.target.checked })}
              />
            </label>
            <label className="flex items-center justify-between text-sm cursor-pointer">
              <span>Large Text Mode</span>
              <input
                type="checkbox"
                checked={settings.large_text_mode}
                onChange={(e) => updateAppSettings({ large_text_mode: e.target.checked })}
              />
            </label>
            <label className="flex items-center justify-between text-sm cursor-pointer">
              <span>Reduced Motion Mode</span>
              <input
                type="checkbox"
                checked={settings.reduced_motion}
                onChange={(e) => updateAppSettings({ reduced_motion: e.target.checked })}
              />
            </label>
          </div>

          {/* Privacy & Local AI */}
          <div className="space-y-3 p-4 rounded-xl bg-slate-50 dark:bg-white/5 border border-slate-200 dark:border-white/10">
            <div className="text-xs font-bold uppercase tracking-wider text-emerald-600 dark:text-[#00E5B0] flex items-center gap-1.5">
              <Shield className="w-4 h-4" /> Privacy & Local AI Engine
            </div>
            <label className="flex items-center justify-between text-sm cursor-pointer">
              <span>Save Report History by Default</span>
              <input
                type="checkbox"
                checked={settings.save_history_by_default}
                onChange={(e) => updateAppSettings({ save_history_by_default: e.target.checked })}
              />
            </label>
            <label className="flex items-center justify-between text-sm cursor-pointer">
              <span>Mask Patient Names & IDs</span>
              <input
                type="checkbox"
                checked={settings.mask_patient_info}
                onChange={(e) => updateAppSettings({ mask_patient_info: e.target.checked })}
              />
            </label>
            <label className="flex items-center justify-between text-sm cursor-pointer">
              <span>Allow External Translation (When Offline Dictionary Insufficient)</span>
              <input
                type="checkbox"
                checked={settings.allow_external_translation}
                onChange={(e) => updateAppSettings({ allow_external_translation: e.target.checked })}
              />
            </label>
            <label className="flex items-center justify-between text-sm cursor-pointer">
              <span>Allow Neural Voice (Kannada / Hindi / English TTS)</span>
              <input
                type="checkbox"
                checked={settings.allow_external_voice}
                onChange={(e) => updateAppSettings({ allow_external_voice: e.target.checked })}
              />
            </label>
            <label className="flex items-center justify-between text-sm cursor-pointer">
              <span>Enable Local Ollama LLM (If Running)</span>
              <input
                type="checkbox"
                checked={settings.ollama_enabled}
                onChange={(e) => updateAppSettings({ ollama_enabled: e.target.checked })}
              />
            </label>
            <div>
              <label className="block text-xs font-semibold mb-1">Ollama Model Name</label>
              <input
                value={settings.ollama_model}
                onChange={(e) => updateAppSettings({ ollama_model: e.target.value })}
                className="w-full px-3 py-2 rounded-lg border border-slate-200 dark:border-white/15 bg-white dark:bg-[#031525] text-sm"
              />
            </div>
          </div>
        </div>
      </div>

      {/* System Health Diagnostics */}
      {systemHealth && (
        <div className="bg-white dark:bg-[#071E34] rounded-2xl border border-slate-200 dark:border-cyan/20 p-5 space-y-3">
          <h3 className="font-heading font-bold text-base flex items-center gap-2">
            <Cpu className="w-4 h-4 text-[#0066FF] dark:text-cyan" />
            <span>Backend & Dependency Diagnostics</span>
          </h3>
          <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-3 text-xs">
            <div className="p-3 rounded-xl border border-slate-200 dark:border-white/10">
              <div className="font-semibold mb-1">SQLite Database</div>
              <div className="flex items-center gap-1.5 text-emerald-600">
                <CheckCircle2 className="w-4 h-4" /> {systemHealth.database}
              </div>
            </div>
            <div className="p-3 rounded-xl border border-slate-200 dark:border-white/10">
              <div className="font-semibold mb-1">Tesseract OCR</div>
              <div className="flex items-center gap-1.5">
                {systemHealth.tesseract?.available ? (
                  <CheckCircle2 className="w-4 h-4 text-emerald-600" />
                ) : (
                  <XCircle className="w-4 h-4 text-red-500" />
                )}
                <span>Packs: {(systemHealth.tesseract?.languages || []).join(', ') || 'None'}</span>
              </div>
            </div>
            <div className="p-3 rounded-xl border border-slate-200 dark:border-white/10">
              <div className="font-semibold mb-1">Local Ollama LLM</div>
              <div className="flex items-center gap-1.5">
                {systemHealth.ollama?.available ? (
                  <CheckCircle2 className="w-4 h-4 text-emerald-600" />
                ) : (
                  <span className="text-amber-600 font-medium">Offline (Using Rule-Based Fallback)</span>
                )}
              </div>
            </div>
            <div className="p-3 rounded-xl border border-slate-200 dark:border-white/10">
              <div className="font-semibold mb-1">Local Voice Engine</div>
              <div>
                en-IN: {systemHealth.voice?.language_support?.['en-IN'] ? 'Ready' : 'Browser'} | kn-IN:{' '}
                {systemHealth.voice?.language_support?.['kn-IN'] ? 'Ready' : 'Check Browser'} | hi-IN:{' '}
                {systemHealth.voice?.language_support?.['hi-IN'] ? 'Ready' : 'Check Browser'}
              </div>
            </div>
          </div>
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

