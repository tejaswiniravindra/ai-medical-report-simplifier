import React, { useState } from 'react';
import { Send, MessageSquare, FileText, ShieldAlert } from 'lucide-react';
import { useApp } from '../hooks/AppContext';
import { api } from '../services/api';

interface ChatMsg {
  role: 'user' | 'assistant';
  text: string;
  pages?: number[];
  mode?: string;
}

const MEDICAL_SUGGESTIONS = [
  'Which results are outside the printed range?',
  'What does the conclusion say?',
  'What is haemoglobin?',
  'What questions can I ask my doctor?',
];

const GENERAL_SUGGESTIONS = [
  'Give me the executive summary',
  'Show statistical totals and averages',
  'What anomalies or missing data were found?',
  'What are the main recommendations?',
];

export const AskMyReport: React.FC<{ onJumpToPage?: (page: number) => void }> = ({ onJumpToPage }) => {
  const { activeReport, language } = useApp();
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [messages, setMessages] = useState<ChatMsg[]>([
    {
      role: 'assistant',
      text: 'Ask me any question about your uploaded file—I will answer strictly from the extracted contents and computed statistics with source references.',
    },
  ]);

  if (!activeReport) {
    return (
      <div className="p-8 text-center text-sm text-[#627D98]">
        Upload or load a file to ask grounded questions about it.
      </div>
    );
  }

  const suggestions = activeReport.results.length > 0 ? MEDICAL_SUGGESTIONS : GENERAL_SUGGESTIONS;

  const sendQuestion = async (qText: string) => {
    const q = qText.trim();
    if (!q || loading) return;
    setInput('');
    setMessages((m) => [...m, { role: 'user', text: q }]);
    setLoading(true);
    try {
      const res = await api.askReport(activeReport.id, q, language);
      setMessages((m) => [
        ...m,
        { role: 'assistant', text: res.answer, pages: res.pages, mode: res.mode },
      ]);
    } catch (err: any) {
      setMessages((m) => [
        ...m,
        { role: 'assistant', text: err?.message || 'Unable to process question right now.' },
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-white dark:bg-[#071E34] rounded-2xl border border-slate-200 dark:border-cyan/20 p-5 flex flex-col h-[560px]">
      <div className="flex items-center justify-between pb-3 border-b border-slate-200 dark:border-white/10">
        <div className="flex items-center gap-2">
          <MessageSquare className="w-5 h-5 text-[#0066FF] dark:text-cyan" />
          <div>
            <h3 className="font-heading font-bold text-base">Ask My Report</h3>
            <p className="text-[11px] text-[#627D98] dark:text-slate-400">
              Grounded strictly in {activeReport.display_name}
            </p>
          </div>
        </div>
        <span className="text-[11px] px-2.5 py-1 rounded-full bg-blue-50 dark:bg-cyan/15 text-[#0066FF] dark:text-cyan font-semibold">
          Educational Q&A
        </span>
      </div>

      {/* Quick Prompts */}
      <div className="flex flex-wrap gap-1.5 py-2.5 border-b border-slate-100 dark:border-white/5">
        {suggestions.map((sq) => (
          <button
            key={sq}
            onClick={() => sendQuestion(sq)}
            className="px-2.5 py-1 rounded-full text-xs bg-slate-100 dark:bg-white/10 hover:bg-blue-50 dark:hover:bg-cyan/20 text-[#102A43] dark:text-slate-200 transition"
          >
            {sq}
          </button>
        ))}
      </div>

      {/* Messages */}
      <div className="flex-1 overflow-y-auto py-4 space-y-3">
        {messages.map((m, idx) => (
          <div key={idx} className={`flex ${m.role === 'user' ? 'justify-end' : 'justify-start'}`}>
            <div
              className={`max-w-[85%] rounded-2xl px-4 py-3 text-sm whitespace-pre-line ${
                m.role === 'user'
                  ? 'bg-[#0066FF] text-white'
                  : 'bg-slate-100 dark:bg-white/10 text-[#102A43] dark:text-slate-100'
              }`}
            >
              <div>{m.text}</div>
              {m.pages && m.pages.length > 0 && (
                <div className="mt-2 flex flex-wrap gap-1.5">
                  {m.pages.map((p) => (
                    <button
                      key={p}
                      onClick={() => onJumpToPage?.(p)}
                      className="inline-flex items-center gap-1 px-2 py-0.5 rounded bg-white/80 dark:bg-[#031525] text-[#0066FF] dark:text-cyan text-[11px] font-semibold"
                    >
                      <FileText className="w-3 h-3" /> Page {p}
                    </button>
                  ))}
                </div>
              )}
              {m.mode && <div className="mt-1 text-[10px] opacity-60">Source engine: {m.mode}</div>}
            </div>
          </div>
        ))}
        {loading && <div className="text-xs text-[#627D98] italic">Checking report contents...</div>}
      </div>

      {/* Input */}
      <form
        onSubmit={(e) => {
          e.preventDefault();
          sendQuestion(input);
        }}
        className="pt-3 border-t border-slate-200 dark:border-white/10 flex gap-2"
      >
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Ask about a test value, medical term, or conclusion..."
          className="flex-1 px-3.5 py-2.5 rounded-xl border border-slate-200 dark:border-white/15 bg-slate-50 dark:bg-white/5 text-sm focus:outline-none focus:border-[#0066FF]"
        />
        <button
          type="submit"
          disabled={loading || !input.trim()}
          className="px-4 py-2.5 rounded-xl bg-[#0066FF] text-white font-semibold text-sm flex items-center gap-1.5 disabled:opacity-50"
        >
          <Send className="w-4 h-4" />
          <span>Ask</span>
        </button>
      </form>
      <div className="mt-2 flex items-center gap-1.5 text-[11px] text-[#627D98]">
        <ShieldAlert className="w-3.5 h-3.5 text-amber-500 shrink-0" />
        <span>Does not diagnose conditions, prescribe medicines, or recommend treatments.</span>
      </div>
    </div>
  );
};

