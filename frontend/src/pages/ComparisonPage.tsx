import React, { useEffect, useState } from 'react';
import { GitCompare, AlertTriangle, ArrowRight } from 'lucide-react';
import { LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid } from 'recharts';
import { api } from '../services/api';

export const ComparisonModule: React.FC = () => {
  const [reports, setReports] = useState<any[]>([]);
  const [selectedIds, setSelectedIds] = useState<string[]>([]);
  const [comparison, setComparison] = useState<any>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    api.getHistory('', true).then((d) => setReports(d.reports || [])).catch(() => {});
  }, []);

  const toggleSelect = (id: string) => {
    setSelectedIds((prev) => (prev.includes(id) ? prev.filter((x) => x !== id) : [...prev, id]));
  };

  const runCompare = async () => {
    if (selectedIds.length < 2) {
      setError('Select at least two reports to compare.');
      return;
    }
    setError(null);
    setLoading(true);
    try {
      const res = await api.compareReports(selectedIds);
      setComparison(res);
    } catch (err: any) {
      setError(err?.message || 'Comparison failed.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-5">
      <div className="bg-white dark:bg-[#071E34] rounded-2xl border border-slate-200 dark:border-cyan/20 p-5 space-y-4">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div>
            <h2 className="font-heading text-xl font-bold flex items-center gap-2">
              <GitCompare className="w-5 h-5 text-[#0066FF] dark:text-cyan" />
              <span>Report Comparison & Historical Trends</span>
            </h2>
            <p className="text-xs text-[#627D98] dark:text-slate-400">
              Select two or more reports for the same person to compare compatible measurements over time.
            </p>
          </div>
          <button
            onClick={runCompare}
            disabled={loading || selectedIds.length < 2}
            className="px-4 py-2 rounded-xl bg-[#0066FF] text-white text-sm font-semibold disabled:opacity-50"
          >
            {loading ? 'Comparing...' : `Compare Selected (${selectedIds.length})`}
          </button>
        </div>

        {reports.length === 0 ? (
          <p className="text-sm text-[#627D98]">Upload or run at least two reports first to compare them.</p>
        ) : (
          <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-2.5">
            {reports.map((rep) => {
              const checked = selectedIds.includes(rep.id);
              return (
                <label
                  key={rep.id}
                  className={`p-3 rounded-xl border cursor-pointer flex items-start gap-2.5 transition ${
                    checked
                      ? 'border-[#0066FF] bg-blue-50/70 dark:bg-cyan/15'
                      : 'border-slate-200 dark:border-white/10'
                  }`}
                >
                  <input
                    type="checkbox"
                    checked={checked}
                    onChange={() => toggleSelect(rep.id)}
                    className="mt-1"
                  />
                  <div className="min-w-0">
                    <div className="font-semibold text-sm truncate">{rep.display_name}</div>
                    <div className="text-xs text-[#627D98]">
                      {rep.report_date || rep.created_at?.slice(0, 10)} • {rep.test_count} tests
                    </div>
                  </div>
                </label>
              );
            })}
          </div>
        )}

        {error && <div className="text-xs text-red-600">{error}</div>}
      </div>

      {comparison && (
        <div className="space-y-4">
          {comparison.comparisons.length === 0 ? (
            <div className="p-6 rounded-2xl bg-white dark:bg-[#071E34] border border-slate-200 dark:border-cyan/20 text-sm text-[#627D98]">
              No overlapping test names were found between the selected reports.
            </div>
          ) : (
            <div className="grid md:grid-cols-2 gap-4">
              {comparison.comparisons.map((c: any) => (
                <div
                  key={c.test_name}
                  className="bg-white dark:bg-[#071E34] rounded-2xl border border-slate-200 dark:border-cyan/20 p-5 space-y-3"
                >
                  <div className="flex items-center justify-between">
                    <h3 className="font-heading font-bold text-base">{c.test_name}</h3>
                    {c.numerical_difference !== null && (
                      <span className="text-xs font-mono px-2.5 py-1 rounded-full bg-slate-100 dark:bg-white/10">
                        Diff: {c.numerical_difference > 0 ? `+${c.numerical_difference}` : c.numerical_difference}{' '}
                        {c.current.unit || ''}
                      </span>
                    )}
                  </div>

                  <div className="flex items-center gap-3 text-sm">
                    <div className="flex-1 p-2.5 rounded-xl bg-slate-50 dark:bg-white/5">
                      <div className="text-[11px] text-[#627D98]">Previous ({c.previous.date})</div>
                      <div className="font-bold">
                        {c.previous.value_raw} {c.previous.unit || ''}
                      </div>
                      <div className="text-[10px] text-[#627D98]">Page {c.previous.page_number}</div>
                    </div>
                    <ArrowRight className="w-4 h-4 text-[#627D98] shrink-0" />
                    <div className="flex-1 p-2.5 rounded-xl bg-blue-50/60 dark:bg-cyan/10">
                      <div className="text-[11px] text-[#0066FF] dark:text-cyan">Current ({c.current.date})</div>
                      <div className="font-bold">
                        {c.current.value_raw} {c.current.unit || ''}
                      </div>
                      <div className="text-[10px] text-[#627D98]">Page {c.current.page_number}</div>
                    </div>
                  </div>

                  {c.unit_mismatch_note && (
                    <div className="p-2 rounded-lg bg-amber-50 text-amber-800 text-xs flex items-center gap-1.5">
                      <AlertTriangle className="w-4 h-4 shrink-0" />
                      <span>{c.unit_mismatch_note}</span>
                    </div>
                  )}

                  {c.compatible_units && c.timeline.some((t: any) => t.value_numeric !== null) && (
                    <div className="h-40">
                      <ResponsiveContainer width="100%" height="100%">
                        <LineChart data={c.timeline}>
                          <CartesianGrid strokeDasharray="3 3" opacity={0.25} />
                          <XAxis dataKey="date" tick={{ fontSize: 10 }} />
                          <YAxis tick={{ fontSize: 10 }} domain={['auto', 'auto']} />
                          <Tooltip />
                          <Line type="monotone" dataKey="value_numeric" stroke="#0066FF" strokeWidth={2.5} dot={{ r: 4 }} />
                        </LineChart>
                      </ResponsiveContainer>
                    </div>
                  )}
                </div>
              ))}
            </div>
          )}
        </div>
      )}
    </div>
  );
};

