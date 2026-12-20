export type LangCode = 'en';

export type AudioLangCode =
  | 'en'
  | 'kn'
  | 'hi'
  | 'te'
  | 'ta'
  | 'ml'
  | 'mr'
  | 'bn'
  | 'gu'
  | 'pa';

export interface AudioLanguageMeta {
  code: AudioLangCode;
  nativeName: string;
  englishName: string;
  locale: string;
}

export const AUDIO_LANGUAGES: AudioLanguageMeta[] = [
  { code: 'en', nativeName: 'English', englishName: 'English', locale: 'en-IN' },
  { code: 'kn', nativeName: 'ಕನ್ನಡ', englishName: 'Kannada', locale: 'kn-IN' },
  { code: 'hi', nativeName: 'हिन्दी', englishName: 'Hindi', locale: 'hi-IN' },
  { code: 'te', nativeName: 'తెలుగు', englishName: 'Telugu', locale: 'te-IN' },
  { code: 'ta', nativeName: 'தமிழ்', englishName: 'Tamil', locale: 'ta-IN' },
  { code: 'ml', nativeName: 'മലയാളം', englishName: 'Malayalam', locale: 'ml-IN' },
  { code: 'mr', nativeName: 'मराठी', englishName: 'Marathi', locale: 'mr-IN' },
  { code: 'bn', nativeName: 'বাংলা', englishName: 'Bengali', locale: 'bn-IN' },
  { code: 'gu', nativeName: 'ગુજરાતી', englishName: 'Gujarati', locale: 'gu-IN' },
  { code: 'pa', nativeName: 'ਪੰਜਾਬੀ', englishName: 'Punjabi', locale: 'pa-IN' },
];

export const UI_STRINGS: Record<LangCode, Record<string, string>> = {
  en: {
    appTitle: 'AMRS',
    tagline: 'Complex Reports. Simple Understanding.',
    navHome: 'Home',
    navDashboard: 'Dashboard',
    navUpload: 'Upload Report',
    navAnalysis: 'Analysis Report',
    navGraphics: 'Graphical Analysis',
    navRecent: 'Recent Reports',
    navHowItWorks: 'How It Works',
    heroHeadline1: 'Understand Your',
    heroHeadline2: 'Medical Reports.',
    heroHeadline3: 'Effortlessly.',
    heroSub:
      'Upload your PDF or image report to extract real contents, read clear English explanations, explore dynamic charts, and listen in 10 spoken languages.',
    btnUploadNow: 'Upload Report',
    btnOpenDashboard: 'Open Dashboard',
    dashWelcome: 'Analysis Dashboard',
    dashSub: 'Live workspace metrics updated automatically from your uploaded reports.',
    dashAnalysed: 'Total Reports Analysed',
    dashUploaded: 'Total Reports Uploaded',
    dashOverviewCard: 'Analysis Overview',
    dashStatusCard: 'Report Processing Status',
    dashRecentTitle: 'Recently Analysed Reports',
    dashQuickAccess: 'Open Latest Analysis',
    uploadTitle: 'Upload Your Report',
    uploadSub: 'Drag & drop or browse a real PDF, JPG, JPEG, or PNG report from your computer.',
    uploadDrop: 'Drag & drop your report file here',
    uploadBrowse: 'Browse Files',
    analyseBtn: 'Analyse Report',
    cancelBtn: 'Cancel Processing',
    secOverview: 'Report Overview',
    secFindings: 'Important Findings',
    secExtracted: 'Extracted Information',
    secValues: 'Key Values and Observations',
    secAbnormal: 'Abnormal or Important Findings',
    secExplanation: 'Detailed Explanation',
    secSummary: 'Final Summary',
    graphicsTitle: 'Graphical Representation of Analysis',
    graphicsSub: 'Dynamic charts generated exclusively from numbers and categories extracted in your report.',
    recentTitle: 'Recent Reports & History',
    recentSub: 'Reports uploaded by you. Open any previous analysis or permanently delete stored files.',
    recentEmpty: 'No user reports uploaded yet. Upload a PDF or image report above to begin.',
    howTitle: 'How AMRS Works',
    howSub: 'Four transparent steps from raw document upload to verified, clear understanding.',
    disclaimer:
      'This application helps explain medical reports for educational purposes. It does not provide a diagnosis or replace professional medical advice.',
  },
};
