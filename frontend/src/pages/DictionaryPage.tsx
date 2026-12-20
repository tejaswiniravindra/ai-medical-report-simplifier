import React, { useEffect, useState } from 'react';
import { BookOpen, Search, Volume2 } from 'lucide-react';
import { api } from '../services/api';

const LETTERS = ['All', ...'ABCDEFGHIJKLMNOPQRSTUVWXYZ'.split('')];

export const DictionaryModule: React.FC = () => {
  const [dictLang, setDictLang] = useState<'en' | 'kn' | 'hi'>('en');
  const [query, setQuery] = useState('');
  const [category, setCategory] = useState('All');
  const [letter, setLetter] = useState('All');
  const [entries, setEntries] = useState<any[]>([]);
  const [categories, setCategories] = useState<string[]>([]);

  useEffect(() => {
    api
      .getDictionary({ q: query, category, letter, lang: dictLang })
      .then((res) => {
        setEntries(res.entries || []);
        setCategories(['All', ...(res.categories || [])]);
      })
      .catch(() => {});
  }, [query, category, letter, dictLang]);

  const speakTerm = (entry: any) => {
    if (!('speechSynthesis' in window)) return;
    window.speechSynthesis.cancel();
    const utter = new SpeechSynthesisUtterance(`${entry.term}. ${entry.meaning}`);
    utter.lang = dictLang === 'kn' ? 'kn-IN' : dictLang === 'hi' ? 'hi-IN' : 'en-IN';
    window.speechSynthesis.speak(utter);
  };

  return (
    <div className="space-y-4">
      <div className="bg-white dark:bg-[#071E34] rounded-2xl border border-slate-200 dark:border-cyan/20 p-5 space-y-4">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div>
            <h2 className="font-heading text-xl font-bold flex items-center gap-2">
              <BookOpen className="w-5 h-5 text-[#0066FF] dark:text-cyan" />
              <span>Verified Medical Terminology Dictionary ({entries.length} entries)</span>
            </h2>
            <p className="text-xs text-[#627D98] dark:text-slate-400">
              Educational medical definitions in English, Kannada, and Hindi.
            </p>
          </div>
          <div className="flex gap-1.5">
            {(['en', 'kn', 'hi'] as const).map((code) => (
              <button
                key={code}
                onClick={() => setDictLang(code)}
                className={`px-3 py-1.5 rounded-lg text-xs font-semibold border ${
                  dictLang === code ? 'bg-[#0066FF] text-white border-[#0066FF]' : 'border-slate-200 dark:border-white/15'
                }`}
              >
                {code === 'en' ? 'English' : code === 'kn' ? 'ಕನ್ನಡ' : 'हिन्दी'}
              </button>
            ))}
          </div>
        </div>

        <div className="flex flex-wrap gap-3">
          <div className="relative flex-1 min-w-[220px]">
            <Search className="w-4 h-4 absolute left-3 top-1/2 -translate-y-1/2 text-slate-400" />
            <input
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="Search medical term, abbreviation, or organ system..."
              className="w-full pl-9 pr-3 py-2 rounded-xl border border-slate-200 dark:border-white/15 bg-slate-50 dark:bg-white/5 text-sm"
            />
          </div>
          <select
            value={category}
            onChange={(e) => setCategory(e.target.value)}
            className="px-3 py-2 rounded-xl border border-slate-200 dark:border-white/15 bg-slate-50 dark:bg-[#031525] text-sm"
          >
            {categories.map((c) => (
              <option key={c} value={c}>
                {c}
              </option>
            ))}
          </select>
        </div>

        {/* Alphabetical Filter */}
        <div className="flex flex-wrap gap-1">
          {LETTERS.map((ltr) => (
            <button
              key={ltr}
              onClick={() => setLetter(ltr)}
              className={`px-2 py-1 rounded text-xs font-semibold ${
                letter === ltr
                  ? 'bg-[#0066FF] text-white'
                  : 'bg-slate-100 dark:bg-white/5 text-[#627D98] hover:bg-blue-50'
              }`}
            >
              {ltr}
            </button>
          ))}
        </div>
      </div>

      <div className="grid md:grid-cols-2 gap-4">
        {entries.map((e) => (
          <div
            key={e.term}
            className="bg-white dark:bg-[#071E34] rounded-2xl border border-slate-200 dark:border-cyan/20 p-4 space-y-2"
          >
            <div className="flex items-start justify-between gap-2">
              <div>
                <h3 className="font-heading font-bold text-base">
                  {e.term}{' '}
                  {e.abbreviation && (
                    <span className="text-xs font-mono text-[#0066FF] dark:text-cyan">({e.abbreviation})</span>
                  )}
                </h3>
                <div className="text-[11px] text-[#627D98]">
                  {e.full_form} • {e.category} • {e.body_system}
                </div>
              </div>
              <button
                onClick={() => speakTerm(e)}
                className="p-1.5 rounded-lg bg-blue-50 dark:bg-cyan/15 text-[#0066FF] dark:text-cyan"
                title="Pronounce"
              >
                <Volume2 className="w-4 h-4" />
              </button>
            </div>
            <p className="text-sm leading-relaxed">{e.meaning}</p>
            <div className="text-[11px] text-[#627D98] flex items-center justify-between pt-1 border-t border-slate-100 dark:border-white/5">
              <span>Pronunciation: /{e.pronunciation}/</span>
              <span>Source: {e.source}</span>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

