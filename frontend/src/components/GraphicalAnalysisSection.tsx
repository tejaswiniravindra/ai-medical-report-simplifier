import React, { useEffect, useMemo, useState } from 'react';
import {
  BarChart,
  Bar,
  PieChart,
  Pie,
  LineChart,
  Line,
  Cell,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
} from 'recharts';
import { BarChart3, PieChart as PieIcon, TrendingUp, Activity, Info } from 'lucide-react';
import { useApp } from '../hooks/AppContext';
import { api } from '../services/api';

const STATUS_COLORS: Record<string, string> = {
  GREEN: '#059669',
  AMBER: '#D97706',
  RED: '#DC2626',
  BLUE: '#0284C7',
  GREY: '#64748B',
};

const SERIES_COLORS = ['#00D9FF', '#00E5B0', '#A78BFA', '#F59E0B', '#EC4899'];

export const GraphicalAnalysisSection: React.FC = () => {
  const { activeReport, userHistory, t } = useApp();
  const [trendSeries, setTrendSeries] = useState<any[]>([]);
  const [trendDates, setTrendDates] = useState<string[]>([]);

  // Fetch multi-report comparison trends automatically when user has 2+ completed real reports
  useEffect(() => {
    const completed = userHistory.filter((r) => r.status === 'completed' && !r.is_sample);
    if (completed.length < 2) {
      setTrendSeries([]);
      setTrendDates([]);
      return;
    }
    const ids = completed.slice(0, 5).map((r) => r.id);
    api
      .compareReports(ids)
      .then((res) => {
        const comps = (res.comparisons || []).filter(
          (c: any) => c.compatible_units && (c.timeline || []).length >= 2
        );
        setTrendSeries(comps.slice(0, 3));
        setTrendDates((res.reports || []).map((r: any) => r.report_date));
      })
      .catch(() => {
        setTrendSeries([]);
      });
  }, [userHistory, activeReport?.id]);

  const results = activeReport?.results || [];
  const comp = activeReport?.comprehensive_analysis;
  const backendCharts = comp?.statistical_analysis?.charts || [];
  const numericStats = comp?.statistical_analysis?.numeric_columns || [];

  const statusBreakdown = useMemo(() => {
    if (!results.length) return [];
    return [
      {
        name: 'Within Range',
        value: results.filter((r) => r.status_label === 'GREEN').length,
        color: STATUS_COLORS.GREEN,
      },
      {
        name: 'Above / Below Range',
        value: results.filter((r) => r.status_label === 'AMBER').length,
        color: STATUS_COLORS.AMBER,
      },
      {
        name: 'Critical Flag',
        value: results.filter((r) => r.status_label === 'RED').length,
        color: STATUS_COLORS.RED,
      },
      {
        name: 'Informational / Review',
        value: results.filter((r) => r.status_label === 'GREY' || r.status_label === 'BLUE').length,
        color: STATUS_COLORS.GREY,
      },
    ].filter((x) => x.value > 0);
  }, [results]);

  // Comparison chart data: normalized % relative to printed upper range (so different units aren't plotted on a misleading raw scale)
  const comparisonData = useMemo(() => {
    return results
      .filter((r) => r.value_numeric !== null && (r.ref_high !== null || r.ref_low !== null))
      .slice(0, 10)
      .map((r) => {
        const val = r.value_numeric as number;
        const refTop = r.ref_high ?? (r.ref_low ? r.ref_low * 1.5 : val);
        const pctOfUpper = refTop > 0 ? Math.round((val / refTop) * 100) : 0;
        return {
          name: r.test_name.length > 16 ? `${r.test_name.slice(0, 14)}…` : r.test_name,
          fullName: r.test_name,
          measuredRaw: `${r.value_raw} ${r.unit || ''}`.trim(),
          rangeRaw: r.ref_range_raw || 'N/A',
          percentOfUpperLimit: pctOfUpper,
          referenceCeilingPct: 100,
          status: r.status_label,
        };
      });
  }, [results]);

  const numericGauges = useMemo(() => {
    return results
      .filter((r) => r.value_numeric !== null && r.ref_low !== null && r.ref_high !== null && (r.ref_high as number) > (r.ref_low as number))
      .slice(0, 10)
      .map((r) => {
        const val = r.value_numeric as number;
        const low = r.ref_low as number;
        const high = r.ref_high as number;
        const span = high - low;
        // Map [low - 0.5*span, high + 0.5*span] onto [0, 100] so low=25%, high=75%
        const minAxis = low - span * 0.5;
        const maxAxis = high + span * 0.5;
        const pos = Math.max(4, Math.min(96, ((val - minAxis) / (maxAxis - minAxis)) * 100));
        return { ...r, gaugePos: pos };
      });
  }, [results]);

  const pageCoverage = useMemo(() => {
    const pages = activeReport?.pages || [];
    const maxWords = Math.max(1, ...pages.map((p) => (p.text || '').trim().split(/\s+/).filter(Boolean).length));
    return pages.map((p) => {
      const wc = (p.text || '').trim().split(/\s+/).filter(Boolean).length;
      return {
        label: p.label || `Page ${p.page_number}`,
        words: wc,
        pct: Math.round((wc / maxWords) * 100),
        confidence: p.avg_confidence ?? 99,
      };
    });
  }, [activeReport]);

  if (!activeReport) {
    return (
      <div className="glass-panel rounded-2xl p-8 text-center space-y-2 text-[#F5FAFF]">
        <BarChart3 className="w-9 h-9 mx-auto text-[#00D9FF] opacity-85" />
        <h3 className="font-heading text-lg font-bold">{t('graphicsTitle')}</h3>
        <p className="text-sm text-slate-300 max-w-lg mx-auto">
          Upload and analyse a report to generate dynamic bar charts, pie distributions, progress indicators, and comparison graphs from real extracted numbers.
        </p>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      {/* Summary Indicators */}
      {results.length > 0 ? (
        <div className="grid grid-cols-2 md:grid-cols-4 gap-3.5">
          {[
            {
              label: 'Total Parameters',
              val: results.length,
              badge: 'Extracted',
              color: 'text-[#00D9FF]',
              border: 'border-[#00D9FF]/30',
            },
            {
              label: 'Within Range',
              val: results.filter((r) => r.status_label === 'GREEN').length,
              badge: 'Normal Interval',
              color: 'text-emerald-400',
              border: 'border-emerald-400/30',
            },
            {
              label: 'Outside Range',
              val: results.filter((r) => r.status_label === 'AMBER').length,
              badge: 'Above / Below',
              color: 'text-amber-400',
              border: 'border-amber-400/30',
            },
            {
              label: 'Critical Flags',
              val: results.filter((r) => r.status_label === 'RED').length,
              badge: 'Lab Alert',
              color: 'text-red-400',
              border: 'border-red-400/30',
            },
          ].map((c) => (
            <div key={c.label} className={`glass-panel rounded-2xl p-4 border ${c.border}`}>
              <div className="text-xs text-slate-300 font-medium">{c.label}</div>
              <div className={`font-heading text-2xl font-bold mt-1 ${c.color}`}>{c.val}</div>
              <div className="text-[11px] text-slate-400 mt-0.5">{c.badge}</div>
            </div>
          ))}
        </div>
      ) : numericStats.length > 0 ? (
        <div className="grid grid-cols-2 md:grid-cols-4 gap-3.5">
          {numericStats.slice(0, 4).map((ns, idx) => (
            <div key={idx} className="glass-panel rounded-2xl p-4 border border-cyan/25">
              <div className="text-xs text-slate-300 truncate">{ns.column} (Total)</div>
              <div className="font-heading text-2xl font-bold mt-1 text-[#00D9FF]">{ns.sum}</div>
              <div className="text-[11px] text-slate-400 mt-0.5">
                Avg: {ns.mean} • Range: {ns.min}–{ns.max}
              </div>
            </div>
          ))}
        </div>
      ) : null}

      {/* Medical Charts Grid */}
      {results.length > 0 && (
        <div className="grid lg:grid-cols-12 gap-5">
          {/* Pie Chart */}
          {statusBreakdown.length > 0 && (
            <div className="lg:col-span-5 glass-panel rounded-2xl p-5 flex flex-col justify-between">
              <div>
                <h3 className="font-heading font-bold text-base flex items-center gap-2 text-[#F5FAFF]">
                  <PieIcon className="w-4 h-4 text-[#00D9FF]" />
                  <span>Result Status Distribution</span>
                </h3>
                <p className="text-xs text-slate-300 mt-1">
                  Proportion of extracted tests within vs outside the report&apos;s printed reference intervals.
                </p>
              </div>
              <div className="h-64 mt-2">
                <ResponsiveContainer width="100%" height="100%">
                  <PieChart>
                    <Pie
                      data={statusBreakdown}
                      dataKey="value"
                      nameKey="name"
                      innerRadius={48}
                      outerRadius={82}
                      paddingAngle={3}
                    >
                      {statusBreakdown.map((entry, idx) => (
                        <Cell key={idx} fill={entry.color} />
                      ))}
                    </Pie>
                    <Tooltip
                      contentStyle={{ backgroundColor: '#041B2E', borderColor: '#00D9FF', color: '#F5FAFF', borderRadius: 10 }}
                    />
                    <Legend wrapperStyle={{ fontSize: 12, color: '#E2E8F0' }} />
                  </PieChart>
                </ResponsiveContainer>
              </div>
            </div>
          )}

          {/* Comparison Bar Chart */}
          {comparisonData.length > 0 && (
            <div className={`${statusBreakdown.length > 0 ? 'lg:col-span-7' : 'lg:col-span-12'} glass-panel rounded-2xl p-5`}>
              <div className="mb-3">
                <h3 className="font-heading font-bold text-base flex items-center gap-2 text-[#F5FAFF]">
                  <BarChart3 className="w-4 h-4 text-[#00E5B0]" />
                  <span>Measured Value vs Printed Upper Limit (% Scale)</span>
                </h3>
                <p className="text-xs text-slate-300 mt-1">
                  Each parameter is shown as a percentage of its own printed upper limit (100% = upper reference limit) to allow fair side-by-side comparison without mixing incompatible units. Hover a bar for exact units.
                </p>
              </div>
              <div className="h-64">
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart data={comparisonData}>
                    <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.1)" />
                    <XAxis dataKey="name" tick={{ fontSize: 10, fill: '#CBD5E1' }} />
                    <YAxis tick={{ fontSize: 10, fill: '#CBD5E1' }} unit="%" />
                    <Tooltip
                      contentStyle={{ backgroundColor: '#041B2E', borderColor: '#00D9FF', color: '#F5FAFF', borderRadius: 10 }}
                      formatter={(_val: any, _name: any, props: any) => [
                        `${props.payload.measuredRaw} (Ref: ${props.payload.rangeRaw}) — ${props.payload.percentOfUpperLimit}% of upper limit`,
                        props.payload.fullName,
                      ]}
                    />
                    <Legend wrapperStyle={{ fontSize: 12, color: '#E2E8F0' }} />
                    <Bar dataKey="percentOfUpperLimit" name="Measured (% of Upper Limit)" radius={[6, 6, 0, 0]}>
                      {comparisonData.map((entry, idx) => (
                        <Cell key={idx} fill={STATUS_COLORS[entry.status] || '#00D9FF'} />
                      ))}
                    </Bar>
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </div>
          )}
        </div>
      )}

      {/* Progress / Reference Range Position Gauges */}
      {numericGauges.length > 0 && (
        <div className="glass-panel rounded-2xl p-5 space-y-4">
          <div>
            <h3 className="font-heading font-bold text-base flex items-center gap-2 text-[#F5FAFF]">
              <Activity className="w-4 h-4 text-[#00D9FF]" />
              <span>Reference Range Position Indicators</span>
            </h3>
            <p className="text-xs text-slate-300 mt-1">
              Green zone marks the printed reference interval [Lower Limit – Upper Limit]. Marker shows your extracted measurement.
            </p>
          </div>
          <div className="grid md:grid-cols-2 gap-4">
            {numericGauges.map((g) => (
              <div key={g.id} className="p-3.5 rounded-xl bg-white/[0.04] border border-white/10 space-y-2">
                <div className="flex items-center justify-between text-xs">
                  <span className="font-semibold text-[#F5FAFF]">{g.test_name}</span>
                  <span className="font-bold text-[#00D9FF]">
                    {g.value_raw} {g.unit || ''}
                  </span>
                </div>
                <div className="relative h-3 rounded-full bg-amber-500/25 overflow-hidden">
                  {/* Normal interval band in center 25% -> 75% */}
                  <div className="absolute top-0 bottom-0 left-[25%] right-[25%] bg-emerald-500/50" />
                  <div
                    className="absolute top-0 bottom-0 w-2 rounded-full -translate-x-1/2 shadow"
                    style={{
                      left: `${g.gaugePos}%`,
                      backgroundColor: STATUS_COLORS[g.status_label] || '#FFFFFF',
                    }}
                  />
                </div>
                <div className="flex justify-between text-[11px] text-slate-400">
                  <span>Lower: {g.ref_low}</span>
                  <span>Printed Range: {g.ref_range_raw}</span>
                  <span>Upper: {g.ref_high}</span>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Historical Multi-Report Line Graph (Only when 2+ compatible reports exist) */}
      {trendSeries.length > 0 && (
        <div className="glass-panel rounded-2xl p-5 space-y-3">
          <div>
            <h3 className="font-heading font-bold text-base flex items-center gap-2 text-[#F5FAFF]">
              <TrendingUp className="w-4 h-4 text-[#00E5B0]" />
              <span>Multi-Report Trend Graph (Compatible Units Over Time)</span>
            </h3>
            <p className="text-xs text-slate-300 mt-1">
              Tracking matching test parameters across your uploaded reports ({trendDates.join(' → ')}).
            </p>
          </div>
          <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-4">
            {trendSeries.map((series, idx) => (
              <div key={series.test_name} className="p-3.5 rounded-xl bg-white/[0.04] border border-white/10">
                <div className="text-xs font-semibold text-[#F5FAFF] mb-2">
                  {series.test_name} ({series.current?.unit || 'value'})
                </div>
                <div className="h-44">
                  <ResponsiveContainer width="100%" height="100%">
                    <LineChart data={series.timeline}>
                      <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.1)" />
                      <XAxis dataKey="date" tick={{ fontSize: 10, fill: '#CBD5E1' }} />
                      <YAxis tick={{ fontSize: 10, fill: '#CBD5E1' }} />
                      <Tooltip
                        contentStyle={{ backgroundColor: '#041B2E', borderColor: '#00D9FF', color: '#F5FAFF', borderRadius: 8 }}
                      />
                      <Line
                        type="monotone"
                        dataKey="value_numeric"
                        name={series.test_name}
                        stroke={SERIES_COLORS[idx % SERIES_COLORS.length]}
                        strokeWidth={2.5}
                        dot={{ r: 4 }}
                      />
                    </LineChart>
                  </ResponsiveContainer>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Backend-Generated Charts for Non-Medical Tabular Reports (CSV / Excel / PDF Tables) */}
      {results.length === 0 && backendCharts.length > 0 && (
        <div className="grid md:grid-cols-2 gap-5">
          {backendCharts.map((ch: any, idx: number) => (
            <div key={idx} className="glass-panel rounded-2xl p-5 space-y-2">
              <h3 className="font-heading font-bold text-base text-[#F5FAFF]">{ch.title}</h3>
              <p className="text-xs text-slate-300">
                Generated directly from extracted tabular rows and computed column values.
              </p>
              <div className="h-60 pt-2">
                <ResponsiveContainer width="100%" height="100%">
                  {ch.type === 'pie' ? (
                    <PieChart>
                      <Pie data={ch.data} dataKey="value" nameKey="name" innerRadius={42} outerRadius={80}>
                        {ch.data.map((_: any, i: number) => (
                          <Cell key={i} fill={SERIES_COLORS[i % SERIES_COLORS.length]} />
                        ))}
                      </Pie>
                      <Tooltip contentStyle={{ backgroundColor: '#041B2E', borderColor: '#00D9FF', color: '#F5FAFF' }} />
                      <Legend wrapperStyle={{ fontSize: 11, color: '#E2E8F0' }} />
                    </PieChart>
                  ) : (
                    <BarChart data={ch.data}>
                      <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.1)" />
                      <XAxis dataKey="label" tick={{ fontSize: 10, fill: '#CBD5E1' }} />
                      <YAxis tick={{ fontSize: 10, fill: '#CBD5E1' }} />
                      <Tooltip contentStyle={{ backgroundColor: '#041B2E', borderColor: '#00D9FF', color: '#F5FAFF' }} />
                      <Legend wrapperStyle={{ fontSize: 11, color: '#E2E8F0' }} />
                      <Bar dataKey="value" name="Extracted Value" fill="#00D9FF" radius={[5, 5, 0, 0]} />
                    </BarChart>
                  )}
                </ResponsiveContainer>
              </div>
            </div>
          ))}
        </div>
      )}

      {/* Honest Narrative-Only Notice + Extraction Progress Indicators */}
      {results.length === 0 && backendCharts.length === 0 && (
        <div className="glass-panel rounded-2xl p-5 space-y-4">
          <div className="flex items-start gap-2.5 text-sm text-slate-200">
            <Info className="w-5 h-5 text-[#00D9FF] shrink-0 mt-0.5" />
            <div>
              <b>No Quantitative Series Found:</b> This document contains written narrative text rather than structured numerical tables, so comparative numerical charts are omitted to avoid misleading graphs. Below is the real page-by-page extraction coverage.
            </div>
          </div>
          <div className="space-y-2.5">
            {pageCoverage.map((pc) => (
              <div key={pc.label} className="space-y-1">
                <div className="flex justify-between text-xs text-slate-300">
                  <span>{pc.label}</span>
                  <span>
                    {pc.words} words extracted • Confidence {pc.confidence}%
                  </span>
                </div>
                <div className="h-2 rounded-full bg-white/10 overflow-hidden">
                  <div
                    className="h-full bg-gradient-to-r from-[#0077FF] to-[#00D9FF]"
                    style={{ width: `${Math.max(6, pc.pct)}%` }}
                  />
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};

