import React, { useState } from 'react';
import { Link, useLocation, useNavigate } from 'react-router-dom';
import {
  Menu,
  X,
  LogIn,
  User,
  LogOut,
  Edit3,
  Save,
  Sun,
  Moon,
} from 'lucide-react';
import { useApp } from '../hooks/AppContext';

export const AmrsLogo: React.FC<{ className?: string }> = ({ className = 'w-8 h-8' }) => (
  <svg viewBox="0 0 40 40" fill="none" className={className} aria-hidden="true">
    <rect x="2" y="2" width="36" height="36" rx="10" fill="#031525" stroke="#00D9FF" strokeWidth="1.75" />
    <path
      d="M7 21h6l3-8 4 14 4-10 3 4h6"
      stroke="#00D9FF"
      strokeWidth="2.3"
      strokeLinecap="round"
      strokeLinejoin="round"
    />
    <circle cx="31" cy="11" r="2.2" fill="#00E5B0" />
  </svg>
);

export const Navbar: React.FC<{ isLanding?: boolean }> = ({ isLanding = false }) => {
  const {
    settings,
    updateAppSettings,
    t,
    user,
    updateUserProfile,
    logoutUser,
  } = useApp();
  const location = useLocation();
  const navigate = useNavigate();
  const [mobileOpen, setMobileOpen] = useState(false);
  const [profileOpen, setProfileOpen] = useState(false);
  const [editProfileOpen, setEditProfileOpen] = useState(false);

  const [editName, setEditName] = useState('');
  const [editUsername, setEditUsername] = useState('');
  const [profileErr, setProfileErr] = useState<string | null>(null);
  const [savingProfile, setSavingProfile] = useState(false);

  const scrollLinks = [
    { label: t('navHome'), sectionId: 'home' },
    { label: t('navDashboard'), sectionId: 'dashboard' },
    { label: t('navUpload'), sectionId: 'upload' },
    { label: t('navAnalysis'), sectionId: 'analysis' },
    { label: t('navGraphics'), sectionId: 'graphics' },
    { label: t('navRecent'), sectionId: 'recent' },
    { label: t('navHowItWorks'), sectionId: 'how-it-works' },
  ];

  const handleSectionScroll = (sectionId: string) => {
    setMobileOpen(false);
    if (location.pathname !== '/') {
      navigate('/');
      setTimeout(() => {
        document.getElementById(sectionId)?.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }, 140);
    } else {
      document.getElementById(sectionId)?.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  };

  const openEditProfile = () => {
    if (!user) return;
    setEditName(user.full_name);
    setEditUsername(user.username);
    setProfileErr(null);
    setProfileOpen(false);
    setEditProfileOpen(true);
  };

  const handleSaveProfile = async (e: React.FormEvent) => {
    e.preventDefault();
    setProfileErr(null);
    setSavingProfile(true);
    try {
      await updateUserProfile({
        full_name: editName.trim(),
        username: editUsername.trim().toLowerCase(),
      });
      setEditProfileOpen(false);
    } catch (err: any) {
      setProfileErr(err?.message || 'Could not update profile.');
    } finally {
      setSavingProfile(false);
    }
  };

  const initials = user
    ? user.full_name
        .split(' ')
        .map((w) => w[0])
        .join('')
        .slice(0, 2)
        .toUpperCase()
    : '';

  return (
    <>
      <header
        className={`fixed top-0 left-0 right-0 z-50 transition-colors duration-300 ${
          isLanding
            ? 'bg-[#031525]/80 backdrop-blur-xl border-b border-cyan/15 text-[#F5FAFF]'
            : 'bg-white/90 dark:bg-[#051B30]/90 backdrop-blur-xl border-b border-slate-200 dark:border-cyan/15 text-[#102A43] dark:text-[#F5FAFF]'
        }`}
      >
        <div className="max-w-7xl mx-auto px-4 sm:px-6 h-16 flex items-center justify-between gap-2">
          <Link to="/" onClick={() => handleSectionScroll('home')} className="flex items-center gap-2.5 shrink-0 group">
            <AmrsLogo className="w-9 h-9 transition-transform group-hover:scale-105" />
            <div className="leading-tight">
              <span className="font-heading font-bold text-lg tracking-tight block">{t('appTitle')}</span>
              <span className="text-[10px] opacity-70 hidden sm:block">{t('tagline')}</span>
            </div>
          </Link>

          {/* Desktop Section Scroll Navigation */}
          <nav className="hidden xl:flex items-center gap-0.5 min-w-0" aria-label="Primary navigation">
            {scrollLinks.map((item) => (
              <button
                key={item.sectionId}
                type="button"
                onClick={() => handleSectionScroll(item.sectionId)}
                className={`px-2.5 py-1.5 rounded-lg text-xs font-semibold transition-colors whitespace-nowrap ${
                  isLanding
                    ? 'text-slate-200 hover:text-[#00D9FF] hover:bg-white/10'
                    : 'text-[#627D98] dark:text-slate-300 hover:text-[#102A43] dark:hover:text-white hover:bg-slate-100 dark:hover:bg-white/5'
                }`}
              >
                {item.label}
              </button>
            ))}
          </nav>

          {/* User Profile & Theme */}
          <div className="flex items-center gap-2 shrink-0">
            {!isLanding && (
              <button
                type="button"
                onClick={() => updateAppSettings({ dark_mode: !settings.dark_mode })}
                aria-label="Toggle Theme"
                title="Toggle Dark Mode"
                className="p-2 rounded-lg border border-slate-200 dark:border-white/15 hover:bg-slate-100 dark:hover:bg-white/10 transition"
              >
                {settings.dark_mode ? <Sun className="w-4 h-4 text-amber-400" /> : <Moon className="w-4 h-4" />}
              </button>
            )}

            {user ? (
              <div className="relative">
                <button
                  type="button"
                  onClick={() => setProfileOpen((o) => !o)}
                  data-testid="user-profile-pill"
                  className={`flex items-center gap-2 pl-1.5 pr-3 py-1 rounded-full border text-xs font-semibold transition ${
                    isLanding
                      ? 'bg-white/10 border-cyan/35 text-white hover:bg-white/15'
                      : 'bg-blue-50 dark:bg-cyan/15 border-blue-200 dark:border-cyan/30 text-[#102A43] dark:text-white'
                  }`}
                >
                  <span className="w-6 h-6 rounded-full bg-gradient-to-br from-[#0077FF] to-[#00D9FF] text-white flex items-center justify-center text-[11px] font-bold">
                    {initials || <User className="w-3.5 h-3.5" />}
                  </span>
                  <span className="max-w-[100px] truncate">{user.username}</span>
                </button>

                {profileOpen && (
                  <div
                    className="absolute right-0 mt-1.5 w-60 rounded-2xl shadow-2xl border border-slate-200 dark:border-cyan/25 bg-white dark:bg-[#061A2E] text-[#102A43] dark:text-[#F5FAFF] p-3 z-50 space-y-2"
                    onMouseLeave={() => setProfileOpen(false)}
                  >
                    <div className="pb-2 border-b border-slate-200 dark:border-white/10">
                      <div className="font-bold text-sm truncate">{user.full_name}</div>
                      <div className="text-xs text-[#0066FF] dark:text-cyan font-mono">@{user.username}</div>
                      <div className="text-[11px] text-[#627D98] dark:text-slate-400 truncate">{user.email}</div>
                    </div>
                    <button
                      type="button"
                      onClick={openEditProfile}
                      className="w-full text-left px-2.5 py-2 rounded-lg text-xs font-semibold hover:bg-slate-100 dark:hover:bg-white/10 flex items-center gap-2"
                    >
                      <Edit3 className="w-3.5 h-3.5 text-[#0066FF] dark:text-cyan" />
                      <span>Edit Profile</span>
                    </button>
                    <button
                      type="button"
                      onClick={async () => {
                        setProfileOpen(false);
                        await logoutUser();
                        navigate('/login');
                      }}
                      className="w-full text-left px-2.5 py-2 rounded-lg text-xs font-semibold text-red-600 hover:bg-red-50 dark:hover:bg-red-900/20 flex items-center gap-2"
                    >
                      <LogOut className="w-3.5 h-3.5" />
                      <span>Sign Out</span>
                    </button>
                  </div>
                )}
              </div>
            ) : (
              <button
                type="button"
                onClick={() => navigate('/login')}
                className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-[#0077FF] text-white hover:brightness-110 transition"
              >
                <LogIn className="w-3.5 h-3.5" />
                <span>Login</span>
              </button>
            )}

            <button
              type="button"
              onClick={() => setMobileOpen((o) => !o)}
              className="xl:hidden p-2 rounded-lg hover:bg-white/10"
              aria-label="Toggle Menu"
            >
              {mobileOpen ? <X className="w-5 h-5" /> : <Menu className="w-5 h-5" />}
            </button>
          </div>
        </div>

        {/* Mobile Drawer */}
        {mobileOpen && (
          <div
            className={`xl:hidden px-4 pb-4 pt-2 border-t ${
              isLanding
                ? 'bg-[#031525]/95 border-cyan/15 text-[#F5FAFF]'
                : 'bg-white dark:bg-[#051B30] border-slate-200 dark:border-cyan/15'
            }`}
          >
            <div className="flex flex-col gap-1">
              {scrollLinks.map((item) => (
                <button
                  key={item.sectionId}
                  type="button"
                  onClick={() => handleSectionScroll(item.sectionId)}
                  className="text-left px-3 py-2 rounded-lg text-sm font-medium hover:bg-cyan/10"
                >
                  {item.label}
                </button>
              ))}
              {!user && (
                <button
                  type="button"
                  onClick={() => {
                    setMobileOpen(false);
                    navigate('/login');
                  }}
                  className="mt-1 px-3 py-2 rounded-lg text-sm font-semibold bg-[#0077FF] text-white text-left"
                >
                  Login / Create Account
                </button>
              )}
            </div>
          </div>
        )}
      </header>

      {/* Edit Profile Modal */}
      {editProfileOpen && user && (
        <div className="fixed inset-0 z-[100] bg-black/60 flex items-center justify-center p-4">
          <form
            onSubmit={handleSaveProfile}
            className="bg-white dark:bg-[#071E34] text-[#102A43] dark:text-[#F5FAFF] rounded-2xl max-w-md w-full p-6 border border-slate-200 dark:border-cyan/25 shadow-2xl space-y-4"
          >
            <div className="flex items-center justify-between">
              <h3 className="font-heading text-lg font-bold">Your Profile</h3>
              <button
                type="button"
                onClick={() => setEditProfileOpen(false)}
                className="p-1 rounded hover:bg-slate-100 dark:hover:bg-white/10"
              >
                <X className="w-4 h-4" />
              </button>
            </div>
            <div>
              <label className="block text-xs font-semibold mb-1">Full Name</label>
              <input
                required
                value={editName}
                onChange={(e) => setEditName(e.target.value)}
                className="w-full px-3 py-2 rounded-lg border border-slate-300 dark:border-white/20 bg-transparent text-sm"
              />
            </div>
            <div>
              <label className="block text-xs font-semibold mb-1">Username</label>
              <input
                required
                value={editUsername}
                onChange={(e) => setEditUsername(e.target.value)}
                className="w-full px-3 py-2 rounded-lg border border-slate-300 dark:border-white/20 bg-transparent text-sm"
              />
            </div>
            <div>
              <label className="block text-xs font-semibold mb-1">Email (Account Identifier)</label>
              <input
                disabled
                value={user.email}
                className="w-full px-3 py-2 rounded-lg border border-slate-200 dark:border-white/10 bg-slate-100 dark:bg-white/5 text-sm opacity-75"
              />
            </div>
            {profileErr && <div className="text-xs text-red-600">{profileErr}</div>}
            <div className="flex justify-end gap-2 pt-2">
              <button
                type="button"
                onClick={() => setEditProfileOpen(false)}
                className="px-4 py-2 rounded-lg text-sm border border-slate-300 dark:border-white/20"
              >
                Cancel
              </button>
              <button
                type="submit"
                disabled={savingProfile}
                className="px-4 py-2 rounded-lg text-sm font-semibold bg-[#0066FF] text-white flex items-center gap-1.5"
              >
                <Save className="w-4 h-4" />
                <span>{savingProfile ? 'Saving...' : 'Save Profile'}</span>
              </button>
            </div>
          </form>
        </div>
      )}
    </>
  );
};
