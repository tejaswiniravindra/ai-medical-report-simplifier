import React, { useMemo, useState } from 'react';
import { RotateCcw, Layers, Eye, EyeOff, Info, FileText } from 'lucide-react';
import { ORGAN_METADATA, OrganId } from '../data/organMetadata';
import { useApp } from '../hooks/AppContext';

export const InteractiveAnatomyExplorer: React.FC<{ onJumpToPage?: (page: number) => void }> = ({
  onJumpToPage,
}) => {
  const { activeReport } = useApp();
  const [selectedOrgan, setSelectedOrgan] = useState<OrganId>('heart');
  const [layers, setLayers] = useState({
    silhouette: true,
    skeleton: true,
    organs: true,
    vessels: true,
  });

  const organList = Object.values(ORGAN_METADATA);
  const currentMeta = ORGAN_METADATA[selectedOrgan];

  const relatedResults = useMemo(() => {
    if (!activeReport || !currentMeta) return [];
    return activeReport.results.filter(
      (r) =>
        r.body_system === currentMeta.system ||
        currentMeta.relatedCategories.some((c) => r.category?.toLowerCase().includes(c.toLowerCase()))
    );
  }, [activeReport, currentMeta]);

  const relatedTerms = useMemo(() => {
    if (!activeReport || !currentMeta) return [];
    return activeReport.terms.filter((t) => t.body_system === currentMeta.system);
  }, [activeReport, currentMeta]);

  const toggleLayer = (k: keyof typeof layers) => {
    setLayers((prev) => ({ ...prev, [k]: !prev[k] }));
  };

  return (
    <div className="grid lg:grid-cols-12 gap-5">
      {/* Left: Video-backed Interactive Anatomical Map */}
      <div className="lg:col-span-7 bg-[#031525] rounded-2xl border border-cyan/25 overflow-hidden flex flex-col min-h-[540px]">
        <div className="p-3 border-b border-cyan/15 flex flex-wrap items-center justify-between gap-2 bg-[#041B2E]">
          <div className="flex items-center gap-1.5 flex-wrap">
            {(['silhouette', 'skeleton', 'organs', 'vessels'] as const).map((layerKey) => (
              <button
                key={layerKey}
                onClick={() => toggleLayer(layerKey)}
                className={`px-2.5 py-1 rounded-lg text-xs font-medium flex items-center gap-1 transition ${
                  layers[layerKey]
                    ? 'bg-cyan/20 text-cyan border border-cyan/40'
                    : 'bg-white/5 text-slate-400 border border-white/10'
                }`}
              >
                {layers[layerKey] ? <Eye className="w-3 h-3" /> : <EyeOff className="w-3 h-3" />}
                <span className="capitalize">{layerKey}</span>
              </button>
            ))}
          </div>
          <button
            onClick={() => setSelectedOrgan('heart')}
            className="px-2.5 py-1 rounded-lg text-xs font-semibold bg-cyan/15 text-cyan hover:bg-cyan/25 flex items-center gap-1"
          >
            <RotateCcw className="w-3.5 h-3.5" />
            <span>Reset View</span>
          </button>
        </div>

        {/* Clean External Video + Interactive Organ Hotspots */}
        <div className="relative flex-1 min-h-[430px] flex items-center justify-center overflow-hidden">
          <video
            autoPlay
            loop
            muted
            playsInline
            src="/media/hero-bg.mp4"
            className="absolute inset-0 w-full h-full object-cover opacity-55 pointer-events-none"
          />
          <div className="absolute inset-0 bg-[#031525]/45 pointer-events-none" />

          <svg viewBox="0 0 320 440" className="relative z-10 h-[390px] w-auto select-none">
            {layers.silhouette && (
              <g opacity="0.55">
                <ellipse cx="160" cy="54" rx="34" ry="40" fill="#0A2239" stroke="#00D9FF" strokeWidth="1.5" />
                <rect x="98" y="102" width="124" height="200" rx="40" fill="#071B2E" stroke="#00D9FF" strokeWidth="1.5" />
              </g>
            )}
            {layers.skeleton && (
              <g opacity={selectedOrgan === 'skeleton' ? 1 : 0.45} className="cursor-pointer" onClick={() => setSelectedOrgan('skeleton')}>
                <line x1="160" y1="95" x2="160" y2="295" stroke="#E2E8F0" strokeWidth="7" strokeDasharray="8 4" />
                {[130, 148, 166, 184, 202].map((y) => (
                  <ellipse key={y} cx="160" cy={y} rx="44" ry="8" fill="none" stroke="#CBD5E1" strokeWidth="2.5" />
                ))}
              </g>
            )}
            {layers.vessels && (
              <g opacity={selectedOrgan === 'blood' ? 1 : 0.65} className="cursor-pointer" onClick={() => setSelectedOrgan('blood')}>
                <path d="M160 72 L160 280 M160 150 L118 220 M160 150 L202 220" stroke="#EF4444" strokeWidth="3.5" fill="none" />
              </g>
            )}
            {layers.organs && (
              <g>
                <circle
                  cx="160"
                  cy="48"
                  r="22"
                  fill="#A78BFA"
                  opacity={selectedOrgan === 'brain' ? 1 : 0.78}
                  stroke={selectedOrgan === 'brain' ? '#FFFFFF' : 'none'}
                  strokeWidth="2.5"
                  className="cursor-pointer"
                  onClick={() => setSelectedOrgan('brain')}
                />
                <ellipse
                  cx="160"
                  cy="110"
                  rx="16"
                  ry="8"
                  fill="#00D9FF"
                  opacity={selectedOrgan === 'thyroid' ? 1 : 0.8}
                  stroke={selectedOrgan === 'thyroid' ? '#FFFFFF' : 'none'}
                  strokeWidth="2"
                  className="cursor-pointer"
                  onClick={() => setSelectedOrgan('thyroid')}
                />
                <ellipse
                  cx="132"
                  cy="164"
                  rx="23"
                  ry="38"
                  fill="#38BDF8"
                  opacity={selectedOrgan === 'lungs' ? 0.95 : 0.65}
                  stroke={selectedOrgan === 'lungs' ? '#FFFFFF' : 'none'}
                  strokeWidth="2"
                  className="cursor-pointer"
                  onClick={() => setSelectedOrgan('lungs')}
                />
                <ellipse
                  cx="188"
                  cy="164"
                  rx="23"
                  ry="38"
                  fill="#38BDF8"
                  opacity={selectedOrgan === 'lungs' ? 0.95 : 0.65}
                  stroke={selectedOrgan === 'lungs' ? '#FFFFFF' : 'none'}
                  strokeWidth="2"
                  className="cursor-pointer"
                  onClick={() => setSelectedOrgan('lungs')}
                />
                <circle
                  cx="168"
                  cy="170"
                  r="16"
                  fill="#F43F5E"
                  opacity={selectedOrgan === 'heart' ? 1 : 0.85}
                  stroke={selectedOrgan === 'heart' ? '#FFFFFF' : 'none'}
                  strokeWidth="2.5"
                  className="cursor-pointer"
                  onClick={() => setSelectedOrgan('heart')}
                />
                <ellipse
                  cx="140"
                  cy="226"
                  rx="27"
                  ry="16"
                  fill="#F59E0B"
                  opacity={selectedOrgan === 'liver' ? 1 : 0.8}
                  stroke={selectedOrgan === 'liver' ? '#FFFFFF' : 'none'}
                  strokeWidth="2"
                  className="cursor-pointer"
                  onClick={() => setSelectedOrgan('liver')}
                />
                <ellipse
                  cx="132"
                  cy="262"
                  rx="11"
                  ry="17"
                  fill="#10B981"
                  opacity={selectedOrgan === 'kidneys' ? 1 : 0.8}
                  stroke={selectedOrgan === 'kidneys' ? '#FFFFFF' : 'none'}
                  strokeWidth="2"
                  className="cursor-pointer"
                  onClick={() => setSelectedOrgan('kidneys')}
                />
                <ellipse
                  cx="188"
                  cy="262"
                  rx="11"
                  ry="17"
                  fill="#10B981"
                  opacity={selectedOrgan === 'kidneys' ? 1 : 0.8}
                  stroke={selectedOrgan === 'kidneys' ? '#FFFFFF' : 'none'}
                  strokeWidth="2"
                  className="cursor-pointer"
                  onClick={() => setSelectedOrgan('kidneys')}
                />
              </g>
            )}
            <text x="160" y="340" textAnchor="middle" fill="#E2E8F0" fontSize="11">
              Click any organ system to inspect linked tests
            </text>
          </svg>
        </div>

        {/* Bottom Organ Quick Selector */}
        <div className="p-2.5 bg-[#041B2E]/95 border-t border-cyan/15 flex flex-wrap gap-1.5">
          {organList.map((org) => (
            <button
              key={org.id}
              onClick={() => setSelectedOrgan(org.id)}
              className={`px-2.5 py-1 rounded-lg text-xs font-medium transition ${
                selectedOrgan === org.id
                  ? 'bg-[#00D9FF] text-[#031525] font-bold'
                  : 'bg-white/10 text-slate-200 hover:bg-white/20'
              }`}
            >
              {org.name.split(' & ')[0]}
            </button>
          ))}
        </div>
      </div>

      {/* Right: Organ Education & Linked Report Findings Panel */}
      <div className="lg:col-span-5 bg-white dark:bg-[#071E34] rounded-2xl border border-slate-200 dark:border-cyan/20 p-5 flex flex-col justify-between">
        <div className="space-y-4">
          <div className="flex items-start justify-between gap-3">
            <div>
              <span className="inline-flex items-center gap-1 text-[11px] font-semibold uppercase tracking-wider text-[#0066FF] dark:text-cyan">
                <Layers className="w-3.5 h-3.5" />
                Educational Anatomy Illustration
              </span>
              <h3 className="font-heading text-2xl font-bold text-[#102A43] dark:text-white mt-1">
                {currentMeta.name}
              </h3>
            </div>
            <span
              className="w-4 h-4 rounded-full shrink-0 mt-1 border border-white/40"
              style={{ backgroundColor: currentMeta.color }}
            />
          </div>

          <div className="p-3.5 rounded-xl bg-slate-50 dark:bg-white/5 border border-slate-200 dark:border-white/10">
            <div className="text-xs font-semibold text-[#627D98] dark:text-slate-400 uppercase mb-1">
              Basic Function
            </div>
            <p className="text-sm text-[#102A43] dark:text-slate-200 leading-relaxed">{currentMeta.summary}</p>
          </div>

          <div>
            <div className="text-xs font-semibold text-[#627D98] dark:text-slate-400 uppercase mb-2">
              Related Test Categories
            </div>
            <div className="flex flex-wrap gap-1.5">
              {currentMeta.relatedCategories.map((cat) => (
                <span
                  key={cat}
                  className="px-2.5 py-1 rounded-full text-xs font-medium bg-blue-50 dark:bg-cyan/15 text-[#0066FF] dark:text-cyan"
                >
                  {cat}
                </span>
              ))}
            </div>
          </div>

          <div>
            <div className="text-xs font-semibold text-[#627D98] dark:text-slate-400 uppercase mb-2">
              Reported Results Linked to This System
            </div>
            {!activeReport ? (
              <p className="text-xs text-[#627D98] dark:text-slate-400 italic">
                Upload or load a sample medical report to see your extracted test values mapped here.
              </p>
            ) : relatedResults.length === 0 && relatedTerms.length === 0 ? (
              <p className="text-xs text-[#627D98] dark:text-slate-400">
                No tests in the currently loaded report ({activeReport.display_name}) directly map to {currentMeta.name}.
              </p>
            ) : (
              <div className="space-y-2 max-h-60 overflow-y-auto pr-1">
                {relatedResults.map((r) => (
                  <div
                    key={r.id}
                    className="p-3 rounded-xl border border-slate-200 dark:border-white/10 bg-slate-50/70 dark:bg-white/5"
                  >
                    <div className="flex items-center justify-between gap-2">
                      <span className="font-semibold text-sm text-[#102A43] dark:text-white">{r.test_name}</span>
                      <span className="text-sm font-bold text-[#0066FF] dark:text-cyan">
                        {r.value_raw} {r.unit || ''}
                      </span>
                    </div>
                    <div className="flex items-center justify-between mt-1 text-xs text-[#627D98] dark:text-slate-300">
                      <span>Range: {r.ref_range_raw || 'Unavailable'}</span>
                      {onJumpToPage ? (
                        <button
                          onClick={() => onJumpToPage(r.page_number)}
                          className="text-[#0066FF] dark:text-cyan hover:underline flex items-center gap-1"
                        >
                          <FileText className="w-3 h-3" /> Page {r.page_number}
                        </button>
                      ) : (
                        <span>Page {r.page_number}</span>
                      )}
                    </div>
                    <p className="text-xs text-[#627D98] dark:text-slate-300 mt-1">{r.explanation}</p>
                  </div>
                ))}
                {relatedTerms.slice(0, 3).map((te) => (
                  <div
                    key={te.id}
                    className="p-2.5 rounded-lg bg-blue-50/60 dark:bg-cyan/10 text-xs text-[#102A43] dark:text-slate-200"
                  >
                    <b>{te.term}</b> (p.{te.page_number}): {te.simple_meaning}
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>

        <div className="mt-4 pt-3 border-t border-slate-200 dark:border-white/10 flex items-start gap-2 text-[11px] text-[#627D98] dark:text-slate-400">
          <Info className="w-4 h-4 shrink-0 text-[#0066FF] dark:text-cyan mt-0.5" />
          <span>
            Educational anatomy illustration only. Organ colours are fixed educational guides and never represent a medical diagnosis.
          </span>
        </div>
      </div>
    </div>
  );
};
