import re
from typing import Dict, Any, List, Tuple
from backend.app.config import Config
from backend.app.medical_dictionary.service import find_term_entry
from backend.app.utils.privacy import EDUCATIONAL_DISCLAIMER

# Clinical localization templates across all 12 supported languages:
# en, kn, hi, ta, te, ml, mr, bn, gu, pa, ur, es
LOCALE_STRINGS: Dict[str, Dict[str, str]] = {
    "en": {
        "disclaimer": EDUCATIONAL_DISCLAIMER,
        "within": "Within the reference range printed in the report.",
        "above": "Above the reference range printed in the report.",
        "below": "Below the reference range printed in the report.",
        "critical": "Explicitly marked critical by the laboratory. Please consult a doctor promptly.",
        "unknown": "Reference range unavailable or requires review.",
        "qualitative": "Informational qualitative finding.",
        "overview_header": "Simplified Report Overview",
        "overview_template": "This document is a {category}. {total} test parameter(s) were extracted: {within} within the printed range, {above} above, and {below} below the printed range.",
        "overview_narrative": "This document is a {category} containing written observations across {pages} page(s).",
        "finding_template": "[Page {page}] {name} is {val} ({status_text}) — Printed range: {ref}.",
        "conclusion_prefix": "Report Conclusion / Impression:",
        "fallback_note": "",
    },
    "kn": {
        "disclaimer": "ಈ ಅಪ್ಲಿಕೇಶನ್ ಶೈಕ್ಷಣಿಕ ಉದ್ದೇಶಗಳಿಗಾಗಿ ವರದಿಗಳನ್ನು ವಿವರಿಸಲು ಸಹಾಯ ಮಾಡುತ್ತದೆ. ಇದು ರೋಗನಿರ್ಣಯವನ್ನು ನೀಡುವುದಿಲ್ಲ ಅಥವಾ ವೃತ್ತಿಪರ ವೈದ್ಯಕೀಯ ಸಲಹೆಗೆ ಬದಲಿಯಾಗಿಲ್ಲ.",
        "within": "ವರದಿಯಲ್ಲಿ ಮುದ್ರಿತವಾದ ಸಾಮಾನ್ಯ ವ್ಯಾಪ್ತಿಯ ಒಳಗಿದೆ.",
        "above": "ವರದಿಯಲ್ಲಿ ಮುದ್ರಿತವಾದ ಸಾಮಾನ್ಯ ವ್ಯಾಪ್ತಿಗಿಂತ ಹೆಚ್ಚಾಗಿದೆ.",
        "below": "ವರದಿಯಲ್ಲಿ ಮುದ್ರಿತವಾದ ಸಾಮಾನ್ಯ ವ್ಯಾಪ್ತಿಗಿಂತ ಕಡಿಮೆಯಾಗಿದೆ.",
        "critical": "ಪ್ರಯೋಗಾಲಯದಿಂದ ತುರ್ತು (ಕ್ರಿಟಿಕಲ್) ಎಂದು ಗುರುತಿಸಲಾಗಿದೆ. ದಯವಿಟ್ಟು ತಕ್ಷಣ ವೈದ್ಯರನ್ನು ಸಂಪರ್ಕಿಸಿ.",
        "unknown": "ಉಲ್ಲೇಖ ವ್ಯಾಪ್ತಿ ಲಭ್ಯವಿಲ್ಲ ಅಥವಾ ಪರಿಶೀಲನೆ ಅಗತ್ಯವಿದೆ.",
        "qualitative": "ಮಾಹಿತಿಯುಕ್ತ ಗುಣಾತ್ಮಕ ಅಂಶ.",
        "overview_header": "ಸರಳೀಕೃತ ವರದಿ ಸಾರಾಂಶ",
        "overview_template": "ಈ ದಾಖಲೆಯು {category} ವರದಿಯಾಗಿದೆ. ಒಟ್ಟು {total} ಪರೀಕ್ಷಾ ಅಂಶಗಳನ್ನು ಗುರುತಿಸಲಾಗಿದೆ: {within} ಸಾಮಾನ್ಯ ವ್ಯಾಪ್ತಿಯಲ್ಲಿವೆ, {above} ವ್ಯಾಪ್ತಿಗಿಂತ ಹೆಚ್ಚಿವೆ, ಮತ್ತು {below} ವ್ಯಾಪ್ತಿಗಿಂತ ಕಡಿಮೆ ಇವೆ.",
        "overview_narrative": "ಈ ದಾಖಲೆಯು {pages} ಪುಟಗಳ ಲಿಖಿತ ವೀಕ್ಷಣೆಗಳನ್ನು ಒಳಗೊಂಡಿರುವ {category} ವರದಿಯಾಗಿದೆ.",
        "finding_template": "[ಪುಟ {page}] {name}: {val} ({status_text}) — ಮುದ್ರಿತ ವ್ಯಾಪ್ತಿ: {ref}.",
        "conclusion_prefix": "ವರದಿಯ ತೀರ್ಮಾನ / ಸಾರಾಂಶ:",
        "fallback_note": "ನಿಖರತೆ ಕಾಪಾಡಲು ಮೂಲ ಸಂಖ್ಯೆಗಳು ಮತ್ತು ವೈದ್ಯಕೀಯ ಘಟಕಗಳನ್ನು ಹಾಗೆಯೇ ಉಳಿಸಲಾಗಿದೆ.",
    },
    "hi": {
        "disclaimer": "यह एप्लिकेशन शैक्षिक उद्देश्यों के लिए रिपोर्ट को समझाने में मदद करता है। यह कोई निदान प्रदान नहीं करता है और न ही पेशेवर चिकित्सा सलाह का विकल्प है।",
        "within": "रिपोर्ट में मुद्रित संदर्भ सीमा के भीतर है।",
        "above": "रिपोर्ट में मुद्रित संदर्भ सीमा से अधिक है।",
        "below": "रिपोर्ट में मुद्रित संदर्भ सीमा से कम है।",
        "critical": "प्रयोगशाला द्वारा इसे महत्वपूर्ण (क्रिटिकल) चिह्नित किया गया है। कृपया शीघ्र डॉक्टर से संपर्क करें।",
        "unknown": "संदर्भ सीमा उपलब्ध नहीं है या समीक्षा आवश्यक है।",
        "qualitative": "सूचनात्मक गुणात्मक निष्कर्ष।",
        "overview_header": "सरलीकृत रिपोर्ट सारांश",
        "overview_template": "यह दस्तावेज़ एक {category} है। कुल {total} परीक्षण पैरामीटर पहचाने गए: {within} मुद्रित सीमा के भीतर, {above} ऊपर, और {below} मुद्रित सीमा से नीचे हैं।",
        "overview_narrative": "यह दस्तावेज़ {pages} पृष्ठ(ों) में लिखित अवलोकनों वाली एक {category} रिपोर्ट है।",
        "finding_template": "[पृष्ठ {page}] {name}: {val} ({status_text}) — मुद्रित सीमा: {ref}.",
        "conclusion_prefix": "रिपोर्ट का निष्कर्ष / इम्प्रेशन:",
        "fallback_note": "सटीकता बनाए रखने के लिए मूल संख्याएँ और इकाइयाँ यथावत रखी गई हैं।",
    },
    "ta": {
        "disclaimer": "இந்தப் பயன்பாடு கல்வி நோக்கங்களுக்காக அறிக்கைகளை எளிமையாக விளக்க உதவுகிறது. இது மருத்துவ நோயறிதல் அல்ல; தகுதியான மருத்துவரை அணுகவும்.",
        "within": "அறிக்கையில் அச்சிடப்பட்ட சாதாரண வரம்பிற்குள் உள்ளது.",
        "above": "அச்சிடப்பட்ட வரம்பை விட அதிகமாக உள்ளது.",
        "below": "அச்சிடப்பட்ட வரம்பை விட குறைவாக உள்ளது.",
        "critical": "ஆய்வகத்தால் அவசரமாகக் குறிக்கப்பட்டது. உடனடியாக மருத்துவரை அணுகவும்.",
        "unknown": "குறிப்பு வரம்பு இல்லை அல்லது சரிபார்ப்பு தேவை.",
        "qualitative": "தகவல் தரும் தரவு.",
        "overview_header": "எளிய அறிக்கை சுருக்கம்",
        "overview_template": "இந்த ஆவணம் ஒரு {category}. மொத்தம் {total} அளவுருக்கள் கண்டறியப்பட்டன: {within} வரம்பிற்குள், {above} அதிகமாக, {below} குறைவாக உள்ளன.",
        "overview_narrative": "இந்த {category} ஆவணம் {pages} பக்க(ங்கள்) கொண்ட எழுத்துப்பூர்வ தகவல்களை உள்ளடக்கியது.",
        "finding_template": "[பக்கம் {page}] {name}: {val} ({status_text}) — வரம்பு: {ref}.",
        "conclusion_prefix": "அறிக்கையின் முடிவு:",
        "fallback_note": "துல்லியத்திற்காக அசல் எண்கள் மற்றும் அலகுகள் மாற்றப்படவில்லை.",
    },
    "te": {
        "disclaimer": "ఈ అప్లికేషన్ విద్యా ప్రయోజనాల కోసం నివేదికలను సులభంగా వివరించడానికి సహాయపడుతుంది. ఇది వైద్య నిర్ధారణ కాదు; దయచేసి వైద్యుడిని సంప్రదించండి.",
        "within": "నివేదికలో ముద్రించిన సాధారణ పరిధిలో ఉంది.",
        "above": "ముద్రించిన పరిధి కంటే ఎక్కువగా ఉంది.",
        "below": "ముద్రించిన పరిధి కంటే తక్కువగా ఉంది.",
        "critical": "ప్రయోగశాల ద్వారా అత్యవసరంగా గుర్తించబడింది. వెంటనే వైద్యుడిని సంప్రదించండి.",
        "unknown": "సూచన పరిధి అందుబాటులో లేదు లేదా సమీక్ష అవసరం.",
        "qualitative": "సమాచార అంశం.",
        "overview_header": "నివేదిక సారాంశం",
        "overview_template": "ఈ పత్రం {category}. మొత్తం {total} పరీక్షా అంశాలు గుర్తించబడ్డాయి: {within} పరిధిలో, {above} పైన, {below} క్రింద ఉన్నాయి.",
        "overview_narrative": "ఈ {category} పత్రంలో {pages} పేజీ(ల)లో వ్రాతపూర్వక పరిశీలనలు ఉన్నాయి.",
        "finding_template": "[పేజీ {page}] {name}: {val} ({status_text}) — పరిధి: {ref}.",
        "conclusion_prefix": "నివేదిక ముగింపు:",
        "fallback_note": "ఖచ్చితత్వం కోసం అసలు సంఖ్యలు మరియు యూనిట్లు అలాగే ఉంచబడ్డాయి.",
    },
    "ml": {
        "disclaimer": "വിദ്യാഭ്യാസ ആവശ്യങ്ങൾക്കായി റിപ്പോർട്ടുകൾ ലളിതമായി വിശദീകരിക്കാൻ ഈ ആപ്പ് സഹായിക്കുന്നു. ഇത് ഒരു രോഗനിർണയമല്ല; യോഗ്യതയുള്ള ഡോക്ടറെ സമീപിക്കുക.",
        "within": "റിപ്പോർട്ടിൽ രേഖപ്പെടുത്തിയ സാധാരണ പരിധിക്കുള്ളിലാണ്.",
        "above": "രേഖപ്പെടുത്തിയ പരിധിക്ക് മുകളിലാണ്.",
        "below": "രേഖപ്പെടുത്തിയ പരിധിക്ക് താഴെയാണ്.",
        "critical": "ലബോറട്ടറി അടിയന്തിരമായി അടയാളപ്പെടുത്തിയിരിക്കുന്നു. ഉടൻ ഡോക്ടറെ കാണുക.",
        "unknown": "റഫറൻസ് പരിധി ലഭ്യമല്ല അല്ലെങ്കിൽ പരിശോധന ആവശ്യമാണ്.",
        "qualitative": "വിവരദായക നിരീക്ഷണം.",
        "overview_header": "ലളിതമായ റിപ്പോർട്ട് അവലോകനം",
        "overview_template": "ഈ രേഖ ഒരു {category} ആണ്. ആകെ {total} പരിശോധനാ ഘടകങ്ങൾ കണ്ടെത്തി: {within} പരിധിക്കുള്ളിൽ, {above} മുകളിൽ, {below} താഴെ.",
        "overview_narrative": "{pages} പേജുകളിലായി എഴുതിയ നിരീക്ഷണങ്ങളുള്ള ഒരു {category} റിപ്പോർട്ടാണിത്.",
        "finding_template": "[പേജ് {page}] {name}: {val} ({status_text}) — പരിധി: {ref}.",
        "conclusion_prefix": "റിപ്പോർട്ട് നിഗമനം:",
        "fallback_note": "കൃത്യതയ്ക്കായി യഥാർത്ഥ സംഖ്യകളും യൂണിറ്റുകളും മാറ്റിയിട്ടില്ല.",
    },
    "mr": {
        "disclaimer": "हा अनुप्रयोग शैक्षणिक उद्देशांसाठी अहवाल सोप्या भाषेत समजावून सांगतो. हे वैद्यकीय निदान नाही; कृपया पात्र डॉक्टरांचा सल्ला घ्या.",
        "within": "अहवालात छापलेल्या सामान्य मर्यादेत आहे.",
        "above": "अहवालात छापलेल्या मर्यादेपेक्षा जास्त आहे.",
        "below": "अहवालात छापलेल्या मर्यादेपेक्षा कमी आहे.",
        "critical": "प्रयोगशाळेने गंभीर (क्रिटिकल) म्हणून चिन्हांकित केले आहे. कृपया त्वरित डॉक्टरांशी संपर्क साधा.",
        "unknown": "संदर्भ मर्यादा उपलब्ध नाही किंवा तपासणी आवश्यक आहे.",
        "qualitative": "माहितीपूर्ण निरीक्षण.",
        "overview_header": "अहवालाचा सोपा सारांश",
        "overview_template": "हा दस्तऐवज {category} आहे. एकूण {total} चाचण्या आढळल्या: {within} मर्यादेत, {above} जास्त आणि {below} कमी आहेत.",
        "overview_narrative": "या {category} दस्तऐवजात {pages} पृष्ठांवर लिखित निरीक्षणे आहेत.",
        "finding_template": "[पृष्ठ {page}] {name}: {val} ({status_text}) — मर्यादा: {ref}.",
        "conclusion_prefix": "अहवालाचा निष्कर्ष:",
        "fallback_note": "अचूकतेसाठी मूळ संख्या आणि एकके तशीच ठेवली आहेत.",
    },
    "bn": {
        "disclaimer": "এই অ্যাপ্লিকেশনটি শিক্ষামূলক উদ্দেশ্যে রিপোর্ট সহজভাবে বুঝতে সাহায্য করে। এটি কোনো রোগ নির্ণয় নয়; অনুগ্রহ করে যোগ্য চিকিৎসকের পরামর্শ নিন।",
        "within": "রিপোর্টে মুদ্রিত স্বাভাবিক সীমার মধ্যে রয়েছে।",
        "above": "রিপোর্টে মুদ্রিত সীমার উপরে রয়েছে।",
        "below": "রিপোর্টে মুদ্রিত সীমার নিচে রয়েছে।",
        "critical": "ল্যাবরেটরি দ্বারা জরুরি (ক্রিটিক্যাল) হিসেবে চিহ্নিত। অনুগ্রহ করে দ্রুত ডাক্তারের সাথে যোগাযোগ করুন।",
        "unknown": "রেফারেন্স সীমা পাওয়া যায়নি বা পর্যালোচনা প্রয়োজন।",
        "qualitative": "তথ্যমূলক পর্যবেক্ষণ।",
        "overview_header": "সহজ রিপোর্ট সারসংক্ষেপ",
        "overview_template": "এই নথিটি একটি {category}। মোট {total}টি প্যারামিটার শনাক্ত হয়েছে: {within}টি সীমার মধ্যে, {above}টি উপরে এবং {below}টি নিচে।",
        "overview_narrative": "এই {category} নথিতে {pages}টি পৃষ্ঠায় লিখিত পর্যবেক্ষণ রয়েছে।",
        "finding_template": "[পৃষ্ঠা {page}] {name}: {val} ({status_text}) — সীমা: {ref}.",
        "conclusion_prefix": "রিপোর্টের উপসংহার:",
        "fallback_note": "সঠিকতার জন্য মূল সংখ্যা এবং একক অপরিবর্তিত রাখা হয়েছে।",
    },
    "gu": {
        "disclaimer": "આ એપ્લિકેશન શૈક્ષણિક હેતુઓ માટે રિપોર્ટ સરળ ભાષામાં સમજાવવામાં મદદ કરે છે. તે તબીબી નિદાન નથી; કૃપા કરીને લાયક ડૉક્ટરની સલાહ લો.",
        "within": "રિપોર્ટમાં છપાયેલી સામાન્ય મર્યાદાની અંદર છે.",
        "above": "છપાયેલી મર્યાદા કરતાં વધુ છે.",
        "below": "છપાયેલી મર્યાદા કરતાં ઓછું છે.",
        "critical": "લેબોરેટરી દ્વારા ગંભીર (ક્રિટિકલ) તરીકે ચિહ્નિત થયેલ છે. કૃપા કરીને તરત જ ડૉક્ટરનો સંપર્ક કરો.",
        "unknown": "સંદર્ભ મર્યાદા ઉપલબ્ધ નથી અથવા સમીક્ષા જરૂરી છે.",
        "qualitative": "માહિતીપ્રદ અવલોકન.",
        "overview_header": "સરળ રિપોર્ટ સારાંશ",
        "overview_template": "આ દસ્તાવેજ {category} છે. કુલ {total} પરિમાણો મળ્યા: {within} મર્યાદામાં, {above} વધુ અને {below} ઓછા છે.",
        "overview_narrative": "આ {category} દસ્તાવેજમાં {pages} પાના પર લેખિત અવલોકનો છે.",
        "finding_template": "[પાનું {page}] {name}: {val} ({status_text}) — મર્યાદા: {ref}.",
        "conclusion_prefix": "રિપોર્ટનો નિષ્કર્ષ:",
        "fallback_note": "ચોકસાઈ માટે મૂળ આંકડા અને એકમો યથાવત રાખવામાં આવ્યા છે.",
    },
    "pa": {
        "disclaimer": "ਇਹ ਐਪਲੀਕੇਸ਼ਨ ਵਿਦਿਅਕ ਉਦੇਸ਼ਾਂ ਲਈ ਰਿਪੋਰਟ ਨੂੰ ਸਰਲ ਭਾਸ਼ਾ ਵਿੱਚ ਸਮਝਾਉਣ ਵਿੱਚ ਮਦਦ ਕਰਦੀ ਹੈ। ਇਹ ਕੋਈ ਡਾਕਟਰੀ ਤਸ਼ਖ਼ੀਸ ਨਹੀਂ ਹੈ; ਕਿਰਪਾ ਕਰਕੇ ਯੋਗ ਡਾਕਟਰ ਨਾਲ ਸਲਾਹ ਕਰੋ।",
        "within": "ਰਿਪੋਰਟ ਵਿੱਚ ਦਰਜ ਸਧਾਰਣ ਸੀਮਾ ਦੇ ਅੰਦਰ ਹੈ।",
        "above": "ਦਰਜ ਸੀਮਾ ਤੋਂ ਵੱਧ ਹੈ।",
        "below": "ਦਰਜ ਸੀਮਾ ਤੋਂ ਘੱਟ ਹੈ।",
        "critical": "ਲੈਬਾਰਟਰੀ ਵੱਲੋਂ ਗੰਭੀਰ (ਕ੍ਰਿਟੀਕਲ) ਵਜੋਂ ਨਿਸ਼ਾਨਬੱਧ ਕੀਤਾ ਗਿਆ ਹੈ। ਕਿਰਪਾ ਕਰਕੇ ਤੁਰੰਤ ਡਾਕਟਰ ਨੂੰ ਮਿਲੋ।",
        "unknown": "ਹਵਾਲਾ ਸੀਮਾ ਉਪਲਬਧ ਨਹੀਂ ਹੈ ਜਾਂ ਸਮੀਖਿਆ ਦੀ ਲੋੜ ਹੈ।",
        "qualitative": "ਜਾਣਕਾਰੀ ਭਰਪੂਰ ਨਿਰੀਖਣ।",
        "overview_header": "ਸਰਲ ਰਿਪੋਰਟ ਸਾਰ",
        "overview_template": "ਇਹ ਦਸਤਾਵੇਜ਼ {category} ਹੈ। ਕੁੱਲ {total} ਟੈਸਟ ਪਛਾਣੇ ਗਏ: {within} ਸੀਮਾ ਦੇ ਅੰਦਰ, {above} ਵੱਧ ਅਤੇ {below} ਘੱਟ ਹਨ।",
        "overview_narrative": "ਇਸ {category} ਦਸਤਾਵੇਜ਼ ਵਿੱਚ {pages} ਪੰਨਿਆਂ ਵਿੱਚ ਲਿਖਤੀ ਵੇਰਵੇ ਹਨ।",
        "finding_template": "[ਪੰਨਾ {page}] {name}: {val} ({status_text}) — ਸੀਮਾ: {ref}.",
        "conclusion_prefix": "ਰਿਪੋਰਟ ਦਾ ਨਤੀਜਾ:",
        "fallback_note": "ਸ਼ੁੱਧਤਾ ਲਈ ਮੂਲ ਅੰਕ ਅਤੇ ਇਕਾਈਆਂ ਜਿਉਂ ਦੀਆਂ ਤਿਉਂ ਰੱਖੀਆਂ ਗਈਆਂ ਹਨ।",
    },
    "ur": {
        "disclaimer": "یہ ایپلیکیشن تعلیمی مقاصد کے لیے رپورٹ کو آسان الفاظ میں سمجھانے میں مدد کرتی ہے۔ یہ طبی تشخیص نہیں ہے؛ براہ کرم مستند ڈاکٹر سے رجوع کریں۔",
        "within": "رپورٹ میں درج معمول کی حد کے اندر ہے۔",
        "above": "رپورٹ میں درج حد سے زیادہ ہے۔",
        "below": "رپورٹ میں درج حد سے کم ہے۔",
        "critical": "لیبارٹری نے اسے تشویشناک (کریٹیکل) قرار دیا ہے۔ براہ کرم فوری ڈاکٹر سے رابطہ کریں۔",
        "unknown": "حوالہ جاتی حد دستیاب نہیں یا جائزہ ضروری ہے۔",
        "qualitative": "معلوماتی مشاہدہ۔",
        "overview_header": "رپورٹ کا آسان خلاصہ",
        "overview_template": "یہ دستاویز {category} ہے۔ کل {total} ٹیسٹ شناخت ہوئے: {within} حد کے اندر، {above} زیادہ اور {below} کم ہیں۔",
        "overview_narrative": "اس {category} دستاویز میں {pages} صفحات پر تحریری مشاہدات شامل ہیں۔",
        "finding_template": "[صفحہ {page}] {name}: {val} ({status_text}) — حد: {ref}۔",
        "conclusion_prefix": "رپورٹ کا نتیجہ:",
        "fallback_note": "درستگی کے لیے اصل اعداد اور اکائیاں برقرار رکھی گئی ہیں۔",
    },
    "es": {
        "disclaimer": "Esta aplicación ayuda a explicar informes en lenguaje sencillo con fines educativos. No proporciona un diagnóstico médico; consulte siempre a un profesional de la salud.",
        "within": "Dentro del rango de referencia impreso en el informe.",
        "above": "Por encima del rango de referencia impreso.",
        "below": "Por debajo del rango de referencia impreso.",
        "critical": "Marcado explícitamente como crítico por el laboratorio. Consulte a un médico de inmediato.",
        "unknown": "Rango de referencia no disponible o requiere revisión.",
        "qualitative": "Hallazgo cualitativo informativo.",
        "overview_header": "Resumen Simplificado del Informe",
        "overview_template": "Este documento es un {category}. Se identificaron {total} parámetro(s): {within} dentro del rango, {above} por encima y {below} por debajo.",
        "overview_narrative": "Este documento es un {category} con observaciones escritas en {pages} página(s).",
        "finding_template": "[Página {page}] {name}: {val} ({status_text}) — Rango impreso: {ref}.",
        "conclusion_prefix": "Conclusión / Impresión del Informe:",
        "fallback_note": "Los valores numéricos y las unidades originales se mantienen intactos para preservar la exactitud.",
    },
}

CATEGORY_TRANSLATIONS: Dict[str, Dict[str, str]] = {
    "kn": {
        "Complete Blood Count": "ಸಂಪೂರ್ಣ ರಕ್ತ ಪರೀಕ್ಷೆ (CBC)",
        "Thyroid Profile": "ಥೈರಾಯ್ಡ್ ಪ್ರೊಫೈಲ್",
        "Liver Function Test": "ಯಕೃತ್ತಿನ ಕಾರ್ಯ ಪರೀಕ್ಷೆ (LFT)",
        "Kidney Function Test": "ಮೂತ್ರಪಿಂಡದ ಕಾರ್ಯ ಪರೀಕ್ಷೆ (KFT)",
        "Blood Sugar Report": "ರಕ್ತದ ಸಕ್ಕರೆ ಪರೀಕ್ಷೆ ವರದಿ",
        "Lipid Profile": "ಲಿಪಿಡ್ ಪ್ರೊಫೈಲ್",
        "General Laboratory Report": "ಸಾಮಾನ್ಯ ಪ್ರಯೋಗಾಲಯ ವರದಿ",
    },
    "hi": {
        "Complete Blood Count": "पूर्ण रक्त गणना (CBC)",
        "Thyroid Profile": "थायरॉयड प्रोफाइल",
        "Liver Function Test": "लिवर फ़ंक्शन टेस्ट (LFT)",
        "Kidney Function Test": "किडनी फ़ंक्शन टेस्ट (KFT)",
        "Blood Sugar Report": "रक्त शर्करा रिपोर्ट",
        "Lipid Profile": "लिपिड प्रोफाइल",
        "General Laboratory Report": "सामान्य प्रयोगशाला रिपोर्ट",
    },
    "es": {
        "Complete Blood Count": "Hemograma Completo (CBC)",
        "Thyroid Profile": "Perfil Tiroideo",
        "Liver Function Test": "Prueba de Función Hepática",
        "Kidney Function Test": "Prueba de Función Renal",
        "Blood Sugar Report": "Informe de Glucosa en Sangre",
        "Lipid Profile": "Perfil Lipídico",
        "General Laboratory Report": "Informe General de Laboratorio",
    },
}

QUESTIONS_TRANSLATIONS: Dict[str, List[str]] = {
    "en": [
        "How do these results relate to my current symptoms and medical history?",
        "What could explain values outside the printed range, and is repeat testing needed?",
        "Are any follow-up tests recommended based on this report?",
    ],
    "kn": [
        "ಈ ಫಲಿತಾಂಶಗಳು ನನ್ನ ಪ್ರಸ್ತುತ ಲಕ್ಷಣಗಳು ಮತ್ತು ಆರೋಗ್ಯ ಇತಿಹಾಸಕ್ಕೆ ಹೇಗೆ ಸಂಬಂಧಿಸಿವೆ?",
        "ಸಾಮಾನ್ಯ ವ್ಯಾಪ್ತಿಯ ಹೊರಗಿರುವ ಮೌಲ್ಯಗಳಿಗೆ ಕಾರಣವೇನಿರಬಹುದು ಮತ್ತು ಮರು ಪರೀಕ್ಷೆ ಅಗತ್ಯವಿದೆಯೇ?",
        "ವರದಿಯ ಆಧಾರದ ಮೇಲೆ ಯಾವುದೇ ಮುಂದಿನ ಪರೀಕ್ಷೆಗಳು ಬೇಕಾಗುತ್ತವೆಯೇ?",
    ],
    "hi": [
        "ये परिणाम मेरे वर्तमान लक्षणों और चिकित्सा इतिहास से कैसे संबंधित हैं?",
        "सीमा से बाहर के मानों का क्या कारण हो सकता है और क्या दोबारा जांच आवश्यक है?",
        "क्या इस रिपोर्ट के आधार पर किसी आगे की जांच की आवश्यकता है?",
    ],
    "ta": [
        "இந்த முடிவுகள் எனது தற்போதைய அறிகுறிகளுடன் எவ்வாறு தொடர்புடையவை?",
        "வரம்பிற்கு வெளியே உள்ள மதிப்புகளுக்கு என்ன காரணம் மற்றும் மறுபரிசோதனை தேவையா?",
    ],
    "te": [
        "ఈ ఫలితాలు నా ప్రస్తుత లక్షణాలతో ఎలా సంబంధం కలిగి ఉన్నాయి?",
        "పరిధి వెలుపల ఉన్న విలువలకు కారణం ఏమిటి మరియు మళ్లీ పరీక్ష అవసరమా?",
    ],
    "ml": [
        "ഈ ഫലങ്ങൾ എന്റെ നിലവിലെ ലക്ഷണങ്ങളുമായി എങ്ങനെ ബന്ധപ്പെട്ടിരിക്കുന്നു?",
        "പരിധിക്ക് പുറത്തുള്ള മൂല്യങ്ങൾക്ക് കാരണമെന്താണ്, വീണ്ടും പരിശോധന ആവശ്യമാണോ?",
    ],
    "mr": [
        "हे निकाल माझ्या सध्याच्या लक्षणांशी कसे संबंधित आहेत?",
        "मर्यादेबाहेरील मूल्यांचे कारण काय असू शकते आणि पुन्हा तपासणी आवश्यक आहे का?",
    ],
    "bn": [
        "এই ফলাফলগুলো আমার বর্তমান লক্ষণগুলোর সাথে কীভাবে সম্পর্কিত?",
        "সীমার বাইরের মানগুলোর কারণ কী হতে পারে এবং পুনরায় পরীক্ষা প্রয়োজন কি?",
    ],
    "gu": [
        "આ પરિણામો મારા હાલના લક્ષણો સાથે કેવી રીતે સંબંધિત છે?",
        "મર્યાદાની બહારના મૂલ્યોનું કારણ શું હોઈ શકે અને શું ફરીથી તપાસ જરૂરી છે?",
    ],
    "pa": [
        "ਇਹ ਨਤੀਜੇ ਮੇਰੇ ਮੌਜੂਦਾ ਲੱਛਣਾਂ ਨਾਲ ਕਿਵੇਂ ਸਬੰਧਤ ਹਨ?",
        "ਸੀਮਾ ਤੋਂ ਬਾਹਰਲੇ ਮਾਪਦੰਡਾਂ ਦਾ ਕੀ ਕਾਰਨ ਹੋ ਸਕਦਾ ਹੈ ਅਤੇ ਕੀ ਦੁਬਾਰਾ ਜਾਂਚ ਦੀ ਲੋੜ ਹੈ?",
    ],
    "ur": [
        "یہ نتائج میری موجودہ علامات اور طبی تاریخ سے کیسے متعلق ہیں؟",
        "حد سے باہر آنے والے نتائج کی کیا وجہ ہو سکتی ہے اور کیا دوبارہ ٹیسٹ ضروری ہے؟",
    ],
    "es": [
        "¿Cómo se relacionan estos resultados con mis síntomas actuales e historial médico?",
        "¿Qué podría explicar los valores fuera de rango y es necesario repetir alguna prueba?",
    ],
}


def protect_clinical_tokens(text: str) -> Tuple[str, Dict[str, str]]:
    """
    Replace numbers, decimals, units, and standard lab abbreviations with placeholders
    before translation so medical values are NEVER altered.
    """
    tokens: Dict[str, str] = {}
    counter = 0

    def _sub(match):
        nonlocal counter
        key = f"__AMRS_{counter}__"
        tokens[key] = match.group(0)
        counter += 1
        return key

    protected = re.sub(
        r"(?:<=|>=|<|>)?\s*\d+(?:,\d{3})*(?:\.\d+)?(?:\s*[\-–—]\s*\d+(?:,\d{3})*(?:\.\d+)?)?\s*"
        r"(?:g/dL|mg/dL|mmol/L|U/L|IU/L|mIU/mL|uIU/mL|ng/mL|pg/mL|%|fL|pg|mEq/L|/cumm|mm/hr|mL/min/1\.73m2)?",
        _sub,
        text,
        flags=re.I,
    )
    return protected, tokens


def restore_clinical_tokens(text: str, tokens: Dict[str, str]) -> str:
    restored = text
    for key, val in tokens.items():
        if key in restored:
            restored = restored.replace(key, val)
        else:
            m_num = re.search(r"(\d+)", key)
            if m_num:
                num = m_num.group(1)
                restored = re.sub(rf"_{{0,2}}\s*AMRS[_\s]*{num}\s*_{{0,2}}", val, restored, flags=re.I)
    return restored


def translate_free_text(
    text: str,
    target_lang: str,
    allow_external: bool = False,
) -> Dict[str, Any]:
    """Translate text safely across all 12 languages while preserving numbers and units."""
    if target_lang == "en" or not text.strip():
        return {"text": text, "translated": True, "engine": "original", "limitation": None}
    if target_lang not in Config.SUPPORTED_LANGUAGES:
        return {"text": text, "translated": False, "engine": "unsupported", "limitation": "Unsupported language code."}

    if not allow_external:
        return {
            "text": text,
            "translated": False,
            "engine": "local_preserved",
            "limitation": "Live free-text translation is off; structured templates and numbers are preserved accurately.",
        }

    try:
        from deep_translator import GoogleTranslator

        protected, tokens = protect_clinical_tokens(text)
        translated = GoogleTranslator(source="auto", target=target_lang).translate(protected)
        restored = restore_clinical_tokens(translated or text, tokens)
        return {"text": restored, "translated": True, "engine": "deep_translator", "limitation": None}
    except Exception:
        return {
            "text": text,
            "translated": False,
            "engine": "local_preserved",
            "limitation": "Live translation unavailable; original text retained to preserve clinical accuracy.",
        }


def localize_report_summary(
    lang: str,
    report_category: str,
    page_count: int,
    base_summary: Dict[str, Any],
    lab_results: List[Dict[str, Any]],
    term_explanations: List[Dict[str, Any]],
    allow_external: bool = False,
) -> Dict[str, Any]:
    """
    Generate localized report summaries, findings, term explanations, and disclaimers
    in any of the 12 supported languages while preserving exact original values and units.
    """
    if lang not in Config.SUPPORTED_LANGUAGES:
        lang = "en"

    if lang == "en":
        return dict(base_summary, language="en", translation_limitation=None)

    loc = LOCALE_STRINGS.get(lang, LOCALE_STRINGS["en"])
    cat_label = CATEGORY_TRANSLATIONS.get(lang, {}).get(report_category, report_category)

    total = len(lab_results)
    within = sum(1 for r in lab_results if r["status_label"] == "GREEN")
    above = sum(1 for r in lab_results if r["direction"] == "above")
    below = sum(1 for r in lab_results if r["direction"] == "below")

    if total > 0:
        overview = loc["overview_template"].format(
            category=cat_label, total=total, within=within, above=above, below=below
        )
    else:
        raw_ov = base_summary.get("overview", "")
        if allow_external and raw_ov:
            overview = translate_free_text(raw_ov, lang, allow_external=True)["text"]
        else:
            overview = loc["overview_narrative"].format(category=cat_label, pages=page_count)

    localized_findings: List[str] = []
    for r in lab_results:
        if r["status_label"] in ("AMBER", "RED"):
            status_key = "critical" if r["status_label"] == "RED" else (r["direction"] or "unknown")
            status_text = loc.get(status_key, loc["unknown"])
            val_str = f"{r['value_raw']} {r['unit'] or ''}".strip()
            ref_str = r["ref_range_raw"] or "N/A"
            localized_findings.append(
                loc["finding_template"].format(
                    page=r["page_number"],
                    name=r["test_name"],
                    val=val_str,
                    status_text=status_text,
                    ref=ref_str,
                )
            )
            entry = find_term_entry(r["normalized_name"])
            if entry and lang in entry:
                localized_findings.append(f"  ↳ {entry['term']}: {entry[lang]['meaning']}")

    if not localized_findings and base_summary.get("key_findings"):
        if allow_external:
            localized_findings = [
                translate_free_text(kf, lang, allow_external=True)["text"]
                for kf in base_summary.get("key_findings", [])[:8]
            ]
        else:
            localized_findings = base_summary.get("key_findings", [])

    limitation = None
    raw_conclusion = base_summary.get("conclusion_explanation", "")
    if allow_external and raw_conclusion:
        tr_conc = translate_free_text(raw_conclusion, lang, allow_external=True)
        conclusion_text = tr_conc["text"]
        limitation = tr_conc["limitation"]
    else:
        conclusion_text = f"{loc['conclusion_prefix']} {raw_conclusion}" if raw_conclusion else ""
        if base_summary.get("key_findings"):
            limitation = loc["fallback_note"]

    localized_terms = []
    for te in term_explanations:
        entry = find_term_entry(te["term"])
        if entry and lang in entry:
            localized_terms.append(
                {
                    **te,
                    "simple_meaning": entry[lang]["meaning"],
                    "purpose": entry[lang]["purpose"],
                }
            )
        else:
            localized_terms.append(te)

    return {
        **base_summary,
        "language": lang,
        "overview": overview,
        "key_findings": localized_findings,
        "conclusion_explanation": conclusion_text,
        "questions_for_doctor": QUESTIONS_TRANSLATIONS.get(lang, QUESTIONS_TRANSLATIONS["en"]),
        "disclaimer": loc["disclaimer"],
        "localized_terms": localized_terms,
        "translation_limitation": limitation,
    }
