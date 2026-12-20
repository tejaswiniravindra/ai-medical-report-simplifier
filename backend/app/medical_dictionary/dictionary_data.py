"""
Verified educational medical terminology dictionary with English, Kannada, and Hindi explanations.
Contains 105+ carefully reviewed terms, abbreviations, full forms, body systems, pronunciation guides,
and authoritative reference sources (e.g., MedlinePlus / WHO / NHS educational references).
"""

MEDICAL_TERMS = [
    {
        "term": "Haemoglobin",
        "aliases": ["Hemoglobin", "Hb", "Hgb"],
        "abbreviation": "Hb",
        "full_form": "Haemoglobin",
        "category": "Complete Blood Count",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "hee-muh-gloh-bin",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A protein in red blood cells that carries oxygen from the lungs to the rest of the body.",
            "purpose": "Checks the oxygen-carrying capacity of blood and helps screen for anaemia or polycythaemia."
        },
        "kn": {
            "meaning": "ಕೆಂಪು ರಕ್ತ ಕಣಗಳಲ್ಲಿರುವ ಒಂದು ಪ್ರೋಟೀನ್, ಇದು ಶ್ವಾಸಕೋಶದಿಂದ ದೇಹದ ಎಲ್ಲಾ ಭಾಗಗಳಿಗೆ ಆಮ್ಲಜನಕವನ್ನು ಸಾಗಿಸುತ್ತದೆ.",
            "purpose": "ರಕ್ತದ ಆಮ್ಲಜನಕ ಸಾಗಿಸುವ ಸಾಮರ್ಥ್ಯವನ್ನು ಮತ್ತು ರಕ್ತಹೀನತೆಯನ್ನು ಪರಿಶೀಲಿಸಲು ಬಳಸಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "लाल रक्त कोशिकाओं में पाया जाने वाला एक प्रोटीन, जो फेफड़ों से शरीर के बाकी हिस्सों तक ऑक्सीजन पहुंचाता है।",
            "purpose": "रक्त की ऑक्सीजन ले जाने की क्षमता और एनीमिया की जांच करने के लिए किया जाता है।"
        }
    },
    {
        "term": "Red Blood Cell Count",
        "aliases": ["RBC", "RBC Count", "Erythrocytes"],
        "abbreviation": "RBC",
        "full_form": "Red Blood Cell Count",
        "category": "Complete Blood Count",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "red blud sel kount",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "The number of red blood cells in a given volume of blood that transport oxygen.",
            "purpose": "Evaluates overall red blood cell production and oxygen delivery."
        },
        "kn": {
            "meaning": "ನಿರ್ದಿಷ್ಟ ಪ್ರಮಾಣದ ರಕ್ತದಲ್ಲಿ ಆಮ್ಲಜನಕವನ್ನು ಸಾಗಿಸುವ ಕೆಂಪು ರಕ್ತ ಕಣಗಳ ಒಟ್ಟು ಸಂಖ್ಯೆ.",
            "purpose": "ದೇಹದಲ್ಲಿ ಕೆಂಪು ರಕ್ತ ಕಣಗಳ ಉತ್ಪಾದನೆ ಮತ್ತು ಆಮ್ಲಜನಕ ಪೂರೈಕೆಯನ್ನು ಅಳೆಯಲು."
        },
        "hi": {
            "meaning": "रक्त की एक निश्चित मात्रा में ऑक्सीजन ले जाने वाली लाल रक्त कोशिकाओं की संख्या।",
            "purpose": "लाल रक्त कोशिकाओं के उत्पादन और ऑक्सीजन आपूर्ति का आकलन करने के लिए।"
        }
    },
    {
        "term": "White Blood Cell Count",
        "aliases": ["WBC", "WBC Count", "Total Leukocyte Count", "TLC", "Leukocytes"],
        "abbreviation": "WBC / TLC",
        "full_form": "White Blood Cell Count",
        "category": "Complete Blood Count",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "wite blud sel kount",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Cells of the immune system that help the body fight infections and inflammation.",
            "purpose": "Helps detect immune responses, infections, or bone marrow conditions."
        },
        "kn": {
            "meaning": "ಸೋಂಕುಗಳು ಮತ್ತು ಉರಿಯೂತದ ವಿರುದ್ಧ ಹೋರಾಡಲು ಸಹಾಯ ಮಾಡುವ ರೋಗನಿರೋಧಕ ವ್ಯವಸ್ಥೆಯ ಬಿಳಿ ರಕ್ತ ಕಣಗಳು.",
            "purpose": "ಸೋಂಕುಗಳು ಅಥವಾ ರೋಗನಿರೋಧಕ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಪತ್ತೆಹಚ್ಚಲು."
        },
        "hi": {
            "meaning": "प्रतिरक्षा प्रणाली की वे कोशिकाएं जो शरीर को संक्रमण और सूजन से लड़ने में मदद करती हैं।",
            "purpose": "संक्रमण या प्रतिरक्षा प्रतिक्रिया का पता लगाने के लिए।"
        }
    },
    {
        "term": "Platelet Count",
        "aliases": ["Platelets", "PLT", "Thrombocytes"],
        "abbreviation": "PLT",
        "full_form": "Platelet Count",
        "category": "Complete Blood Count",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "playt-lit kount",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Tiny blood cell fragments that stick together to help blood clot and stop bleeding.",
            "purpose": "Checks the blood's ability to form clots properly."
        },
        "kn": {
            "meaning": "ರಕ್ತಸ್ರಾವವನ್ನು ನಿಲ್ಲಿಸಲು ಮತ್ತು ರಕ್ತ ಹೆಪ್ಪುಗಟ್ಟಲು ಸಹಾಯ ಮಾಡುವ ಸಣ್ಣ ರಕ್ತ ಕಣಗಳು.",
            "purpose": "ರಕ್ತ ಹೆಪ್ಪುಗಟ್ಟುವ ಸಾಮರ್ಥ್ಯವನ್ನು ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "रक्त की छोटी कोशिकाएं जो रक्तस्राव रोकने और थक्का जमाने में मदद करती हैं।",
            "purpose": "रक्त के थक्के जमने की क्षमता की जांच करने के लिए।"
        }
    },
    {
        "term": "Haematocrit",
        "aliases": ["Hematocrit", "HCT", "PCV", "Packed Cell Volume"],
        "abbreviation": "HCT / PCV",
        "full_form": "Haematocrit / Packed Cell Volume",
        "category": "Complete Blood Count",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "hee-mat-uh-krit",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "The percentage of total blood volume made up of red blood cells.",
            "purpose": "Helps assess hydration status, anaemia, or elevated red cell concentration."
        },
        "kn": {
            "meaning": "ಒಟ್ಟು ರಕ್ತದ ಪ್ರಮಾಣದಲ್ಲಿ ಕೆಂಪು ರಕ್ತ ಕಣಗಳು ಆಕ್ರಮಿಸಿರುವ ಶೇಕಡಾವಾರು ಪ್ರಮಾಣ.",
            "purpose": "ದೇಹದ ನೀರಿನ ಅಂಶ ಮತ್ತು ರಕ್ತಹೀನತೆಯನ್ನು ಅಳೆಯಲು."
        },
        "hi": {
            "meaning": "कुल रक्त की मात्रा में लाल रक्त कोशिकाओं का प्रतिशत।",
            "purpose": "एनीमिया और शरीर में तरल पदार्थ के संतुलन की जांच के लिए।"
        }
    },
    {
        "term": "Mean Corpuscular Volume",
        "aliases": ["MCV"],
        "abbreviation": "MCV",
        "full_form": "Mean Corpuscular Volume",
        "category": "Complete Blood Count",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "meen kor-pus-kyoo-lar vol-yoom",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "The average size (volume) of individual red blood cells.",
            "purpose": "Helps classify types of anaemia based on whether red cells are smaller or larger than usual."
        },
        "kn": {
            "meaning": "ಪ್ರತಿ ಕೆಂಪು ರಕ್ತ ಕಣದ ಸರಾಸರಿ ಗಾತ್ರ.",
            "purpose": "ಕೆಂಪು ರಕ್ತ ಕಣಗಳು ಸಾಮಾನ್ಯಕ್ಕಿಂತ ಚಿಕ್ಕದಾಗಿವೆಯೇ ಅಥವಾ ದೊಡ್ಡದಾಗಿವೆಯೇ ಎಂದು ತಿಳಿಯಲು."
        },
        "hi": {
            "meaning": "व्यक्तिगत लाल रक्त कोशिकाओं का औसत आकार।",
            "purpose": "यह जानने के लिए कि लाल रक्त कोशिकाएं सामान्य से छोटी हैं या बड़ी।"
        }
    },
    {
        "term": "Mean Corpuscular Haemoglobin",
        "aliases": ["MCH"],
        "abbreviation": "MCH",
        "full_form": "Mean Corpuscular Haemoglobin",
        "category": "Complete Blood Count",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "meen kor-pus-kyoo-lar hee-muh-gloh-bin",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "The average amount of haemoglobin inside each red blood cell.",
            "purpose": "Supports evaluation of red blood cell oxygen-carrying content."
        },
        "kn": {
            "meaning": "ಪ್ರತಿ ಕೆಂಪು ರಕ್ತ ಕಣದಲ್ಲಿರುವ ಸರಾಸರಿ ಹಿಮೋಗ್ಲೋಬಿನ್ ಪ್ರಮಾಣ.",
            "purpose": "ಪ್ರತಿ ಕಣದಲ್ಲಿನ ಆಮ್ಲಜನಕ ಸಾಗಿಸುವ ಪ್ರೋಟೀನ್ ಮಟ್ಟವನ್ನು ಅಳೆಯಲು."
        },
        "hi": {
            "meaning": "प्रत्येक लाल रक्त कोशिका के भीतर हीमोग्लोबिन की औसत मात्रा।",
            "purpose": "लाल रक्त कोशिकाओं में हीमोग्लोबिन की मात्रा का मूल्यांकन करने के लिए।"
        }
    },
    {
        "term": "Mean Corpuscular Haemoglobin Concentration",
        "aliases": ["MCHC"],
        "abbreviation": "MCHC",
        "full_form": "Mean Corpuscular Haemoglobin Concentration",
        "category": "Complete Blood Count",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "em-see-aych-see",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "The average concentration of haemoglobin within a given volume of red blood cells.",
            "purpose": "Indicates how densely packed haemoglobin is inside red blood cells."
        },
        "kn": {
            "meaning": "ಕೆಂಪು ರಕ್ತ ಕಣಗಳ ಒಳಗೆ ಹಿಮೋಗ್ಲೋಬಿನ್ ಎಷ್ಟು ಸಾಂದ್ರವಾಗಿದೆ ಎಂಬುದರ ಅಳತೆ.",
            "purpose": "ರಕ್ತಹೀನತೆಯ ಸ್ವರೂಪವನ್ನು ಗುರುತಿಸಲು ಸಹಾಯ ಮಾಡುತ್ತದೆ."
        },
        "hi": {
            "meaning": "लाल रक्त कोशिकाओं के भीतर हीमोग्लोबिन की औसत सांद्रता।",
            "purpose": "एनीमिया के प्रकार को समझने में मदद करता है।"
        }
    },
    {
        "term": "Red Cell Distribution Width",
        "aliases": ["RDW", "RDW-CV"],
        "abbreviation": "RDW",
        "full_form": "Red Cell Distribution Width",
        "category": "Complete Blood Count",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "ar-dee-dub-ul-yoo",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Measures the variation in size among red blood cells.",
            "purpose": "Helps identify mixed nutritional deficiencies or blood cell size differences."
        },
        "kn": {
            "meaning": "ಕೆಂಪು ರಕ್ತ ಕಣಗಳ ಗಾತ್ರದಲ್ಲಿನ ವ್ಯತ್ಯಾಸವನ್ನು ಅಳೆಯುವ ಪರೀಕ್ಷೆ.",
            "purpose": "ರಕ್ತ ಕಣಗಳ ಗಾತ್ರದಲ್ಲಿನ ಅಸಮಾನತೆಯನ್ನು ತಿಳಿಯಲು."
        },
        "hi": {
            "meaning": "लाल रक्त कोशिकाओं के आकार में भिन्नता को मापता है।",
            "purpose": "पोषण संबंधी कमियों या कोशिका आकार के अंतर की पहचान करने में मदद करता है।"
        }
    },
    {
        "term": "Neutrophils",
        "aliases": ["Neutrophil", "Polymorphs"],
        "abbreviation": "NEUT",
        "full_form": "Neutrophils",
        "category": "Complete Blood Count",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "noo-truh-fils",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "The most common type of white blood cell that responds quickly to bacterial infections.",
            "purpose": "Evaluates the body's front-line immune defense."
        },
        "kn": {
            "meaning": "ಬ್ಯಾಕ್ಟೀರಿಯಾ ಸೋಂಕುಗಳಿಗೆ ವೇಗವಾಗಿ ಪ್ರತಿಕ್ರಿಯಿಸುವ ಪ್ರಮುಖ ಬಿಳಿ ರಕ್ತ ಕಣಗಳು.",
            "purpose": "ದೇಹದ ರೋಗನಿರೋಧಕ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "सबसे आम प्रकार की श्वेत रक्त कोशिका जो जीवाणु संक्रमण के प्रति तेजी से प्रतिक्रिया करती है।",
            "purpose": "शरीर की प्रतिरक्षा सुरक्षा का मूल्यांकन करने के लिए।"
        }
    },
    {
        "term": "Lymphocytes",
        "aliases": ["Lymphocyte"],
        "abbreviation": "LYM",
        "full_form": "Lymphocytes",
        "category": "Complete Blood Count",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "lim-fuh-sites",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "White blood cells (T cells and B cells) that play a central role in viral defense and immune memory.",
            "purpose": "Assesses immune response, especially during viral illnesses."
        },
        "kn": {
            "meaning": "ವೈರಸ್ ಸೋಂಕುಗಳ ವಿರುದ್ಧ ರಕ್ಷಣೆ ನೀಡುವ ಬಿಳಿ ರಕ್ತ ಕಣಗಳ ಒಂದು ವಿಧ.",
            "purpose": "ರೋಗನಿರೋಧಕ ಶಕ್ತಿಯ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ತಿಳಿಯಲು."
        },
        "hi": {
            "meaning": "श्वेत रक्त कोशिकाएं जो वायरल संक्रमण और प्रतिरक्षा स्मृति में मुख्य भूमिका निभाती हैं।",
            "purpose": "विशेष रूप से वायरल संक्रमण के दौरान प्रतिरक्षा प्रणाली की जांच के लिए।"
        }
    },
    {
        "term": "Monocytes",
        "aliases": ["Monocyte"],
        "abbreviation": "MONO",
        "full_form": "Monocytes",
        "category": "Complete Blood Count",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "mon-uh-sites",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "White blood cells that help clear dead cells and fight chronic infections.",
            "purpose": "Part of the differential white cell count checking immune activity."
        },
        "kn": {
            "meaning": "ಸತ್ತ ಕಣಗಳನ್ನು ಸ್ವಚ್ಛಗೊಳಿಸಲು ಮತ್ತು ದೀರ್ಘಕಾಲದ ಸೋಂಕುಗಳ ವಿರುದ್ಧ ಹೋರಾಡಲು ಸಹಾಯ ಮಾಡುವ ಬಿಳಿ ರಕ್ತ ಕಣಗಳು.",
            "purpose": "ರೋಗನಿರೋಧಕ ವ್ಯವಸ್ಥೆಯ ಚಟುವಟಿಕೆಯನ್ನು ಅಳೆಯಲು."
        },
        "hi": {
            "meaning": "श्वेत रक्त कोशिकाएं जो मृत कोशिकाओं को साफ करने और संक्रमण से लड़ने में मदद करती हैं।",
            "purpose": "प्रतिरक्षा गतिविधि की जांच करने वाले श्वेत रक्त कोशिका गणना का हिस्सा।"
        }
    },
    {
        "term": "Eosinophils",
        "aliases": ["Eosinophil"],
        "abbreviation": "EOS",
        "full_form": "Eosinophils",
        "category": "Complete Blood Count",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "ee-uh-sin-uh-fils",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "White blood cells commonly involved in allergic reactions and responses to parasitic infections.",
            "purpose": "Helps investigate allergies, asthma, or eosinophil-related inflammation."
        },
        "kn": {
            "meaning": "ಅಲರ್ಜಿ ಪ್ರತಿಕ್ರಿಯೆಗಳು ಮತ್ತು ಪರಾವಲಂಬಿ ಸೋಂಕುಗಳಿಗೆ ಪ್ರತಿಕ್ರಿಯಿಸುವ ಬಿಳಿ ರಕ್ತ ಕಣಗಳು.",
            "purpose": "ಅಲರ್ಜಿ ಅಥವಾ ಅಸ್ತಮಾ ಸಂಬಂಧಿತ ಬದಲಾವಣೆಗಳನ್ನು ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "श्वेत रक्त कोशिकाएं जो आमतौर पर एलर्जी और परजीवी संक्रमण में सक्रिय होती हैं।",
            "purpose": "एलर्जी या सूजन की जांच करने में मदद करता है।"
        }
    },
    {
        "term": "Basophils",
        "aliases": ["Basophil"],
        "abbreviation": "BASO",
        "full_form": "Basophils",
        "category": "Complete Blood Count",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "bay-suh-fils",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A small group of white blood cells involved in allergic and inflammatory responses.",
            "purpose": "Included in a complete white blood cell differential."
        },
        "kn": {
            "meaning": "ಅಲರ್ಜಿ ಮತ್ತು ಉರಿಯೂತದ ಪ್ರತಿಕ್ರಿಯೆಗಳಲ್ಲಿ ಪಾಲ್ಗೊಳ್ಳುವ ಅತಿ ಕಡಿಮೆ ಸಂಖ್ಯೆಯ ಬಿಳಿ ರಕ್ತ ಕಣಗಳು.",
            "purpose": "ರಕ್ತದ ಬಿಳಿ ಕಣಗಳ ಸಂಪೂರ್ಣ ವಿಭಜನೆಯಲ್ಲಿ ಪರೀಕ್ಷಿಸಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "एलर्जी और सूजन संबंधी प्रतिक्रियाओं में शामिल श्वेत रक्त कोशिकाओं का एक छोटा समूह।",
            "purpose": "पूर्ण श्वेत रक्त कोशिका अंतर गणना में शामिल।"
        }
    },
    {
        "term": "Erythrocyte Sedimentation Rate",
        "aliases": ["ESR"],
        "abbreviation": "ESR",
        "full_form": "Erythrocyte Sedimentation Rate",
        "category": "Inflammation",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "ee-es-ar",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Measures how quickly red blood cells settle at the bottom of a test tube in one hour.",
            "purpose": "A general, non-specific indicator of inflammation in the body."
        },
        "kn": {
            "meaning": "ಒಂದು ಗಂಟೆಯಲ್ಲಿ ಕೆಂಪು ರಕ್ತ ಕಣಗಳು ಟ್ಯೂಬ್‌ನ ತಳಕ್ಕೆ ಎಷ್ಟು ವೇಗವಾಗಿ ಇಳಿಯುತ್ತವೆ ಎಂಬುದರ ಅಳತೆ.",
            "purpose": "ದೇಹದಲ್ಲಿನ ಉರಿಯೂತದ ಸಾಮಾನ್ಯ ಸೂಚಕವಾಗಿದೆ."
        },
        "hi": {
            "meaning": "यह मापता है कि एक घंटे में लाल रक्त कोशिकाएं टेस्ट ट्यूब के नीचे कितनी तेजी से बैठती हैं।",
            "purpose": "शरीर में सूजन का एक सामान्य संकेतक है।"
        }
    },
    {
        "term": "Fasting Blood Sugar",
        "aliases": ["FBS", "Fasting Glucose", "Fasting Plasma Glucose", "FPG"],
        "abbreviation": "FBS",
        "full_form": "Fasting Blood Sugar",
        "category": "Blood Sugar",
        "body_system": "Endocrine & Metabolic",
        "pronunciation": "fast-ing blud shug-er",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "The amount of glucose (sugar) in the blood after not eating for at least 8 hours.",
            "purpose": "Screens for and monitors blood glucose regulation and diabetes."
        },
        "kn": {
            "meaning": "ಕನಿಷ್ಠ 8 ಗಂಟೆಗಳ ಉಪವಾಸದ ನಂತರ ರಕ್ತದಲ್ಲಿರುವ ಸಕ್ಕರೆಯ (ಗ್ಲೂಕೋಸ್) ಪ್ರಮಾಣ.",
            "purpose": "ಮಧುಮೇಹ ಮತ್ತು ರಕ್ತದ ಸಕ್ಕರೆ ನಿಯಂತ್ರಣವನ್ನು ಪರೀಕ್ಷಿಸಲು."
        },
        "hi": {
            "meaning": "कम से कम 8 घंटे खाली पेट रहने के बाद रक्त में ग्लूकोज (शुगर) की मात्रा।",
            "purpose": "रक्त शर्करा नियंत्रण और मधुमेह की जांच के लिए।"
        }
    },
    {
        "term": "Postprandial Blood Sugar",
        "aliases": ["PPBS", "Post Prandial Glucose", "PP Glucose"],
        "abbreviation": "PPBS",
        "full_form": "Postprandial Blood Sugar",
        "category": "Blood Sugar",
        "body_system": "Endocrine & Metabolic",
        "pronunciation": "pohst-pran-dee-uhl blud shug-er",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Blood glucose level measured typically two hours after starting a meal.",
            "purpose": "Shows how the body handles sugar after eating."
        },
        "kn": {
            "meaning": "ಊಟ ಮಾಡಿದ ಸಾಮಾನ್ಯವಾಗಿ ಎರಡು ಗಂಟೆಗಳ ನಂತರ ಅಳೆಯುವ ರಕ್ತದ ಸಕ್ಕರೆ ಮಟ್ಟ.",
            "purpose": "ಆಹಾರ ಸೇವನೆಯ ನಂತರ ದೇಹವು ಸಕ್ಕರೆಯನ್ನು ಹೇಗೆ ನಿಯಂತ್ರಿಸುತ್ತದೆ ಎಂದು ತಿಳಿಯಲು."
        },
        "hi": {
            "meaning": "भोजन शुरू करने के आमतौर पर दो घंटे बाद मापा गया रक्त शर्करा स्तर।",
            "purpose": "यह दर्शाता है कि शरीर खाने के बाद शुगर को कैसे नियंत्रित करता है।"
        }
    },
    {
        "term": "Random Blood Sugar",
        "aliases": ["RBS", "Random Glucose"],
        "abbreviation": "RBS",
        "full_form": "Random Blood Sugar",
        "category": "Blood Sugar",
        "body_system": "Endocrine & Metabolic",
        "pronunciation": "ran-dum blud shug-er",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Blood glucose level measured at any time of the day regardless of when the person last ate.",
            "purpose": "Provides an immediate snapshot of blood sugar levels."
        },
        "kn": {
            "meaning": "ಆಹಾರ ಸೇವನೆಯ ಸಮಯವನ್ನು ಲೆಕ್ಕಿಸದೆ ದಿನದ ಯಾವುದೇ ಸಮಯದಲ್ಲಿ ಅಳೆಯುವ ರಕ್ತದ ಸಕ್ಕರೆ ಮಟ್ಟ.",
            "purpose": "ತಕ್ಷಣದ ರಕ್ತದ ಸಕ್ಕರೆ ಮಟ್ಟವನ್ನು ತಿಳಿಯಲು."
        },
        "hi": {
            "meaning": "दिन के किसी भी समय मापा गया रक्त शर्करा स्तर, चाहे व्यक्ति ने आखिरी बार कभी भी खाया हो।",
            "purpose": "रक्त शर्करा के स्तर की तत्काल जानकारी के लिए।"
        }
    },
    {
        "term": "HbA1c",
        "aliases": ["Glycated Haemoglobin", "Glycated Hemoglobin", "A1C"],
        "abbreviation": "HbA1c",
        "full_form": "Glycated Haemoglobin",
        "category": "Blood Sugar",
        "body_system": "Endocrine & Metabolic",
        "pronunciation": "aych-bee-ay-wun-see",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Shows the average blood sugar level over the past 2 to 3 months by measuring sugar attached to haemoglobin.",
            "purpose": "Monitors long-term blood sugar control."
        },
        "kn": {
            "meaning": "ಕಳೆದ 2 ರಿಂದ 3 ತಿಂಗಳ ಸರಾಸರಿ ರಕ್ತದ ಸಕ್ಕರೆ ಮಟ್ಟವನ್ನು ತೋರಿಸುವ ಪರೀಕ್ಷೆ.",
            "purpose": "ದೀರ್ಘಕಾಲದ ರಕ್ತದ ಸಕ್ಕರೆ ನಿಯಂತ್ರಣವನ್ನು ಮೇಲ್ವಿಚಾರಣೆ ಮಾಡಲು."
        },
        "hi": {
            "meaning": "पिछले 2 से 3 महीनों के औसत रक्त शर्करा स्तर को दर्शाने वाली जांच।",
            "purpose": "दीर्घकालिक रक्त शर्करा नियंत्रण की निगरानी के लिए।"
        }
    },
    {
        "term": "Total Cholesterol",
        "aliases": ["Cholesterol", "Serum Cholesterol"],
        "abbreviation": "TC",
        "full_form": "Total Cholesterol",
        "category": "Lipid Profile",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "toh-tul kuh-les-tuh-rol",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "The overall amount of cholesterol (a waxy fat-like substance) circulating in the blood.",
            "purpose": "Part of assessing cardiovascular lipid balance."
        },
        "kn": {
            "meaning": "ರಕ್ತದಲ್ಲಿ ಸಂಚರಿಸುವ ಒಟ್ಟು ಕೊಲೆಸ್ಟ್ರಾಲ್ (ಕೊಬ್ಬಿನಂತಹ ಅಂಶ) ಪ್ರಮಾಣ.",
            "purpose": "ಹೃದಯ ಮತ್ತು ರಕ್ತನಾಳಗಳ ಕೊಬ್ಬಿನ ಸಮತೋಲನವನ್ನು ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "रक्त में मौजूद कुल कोलेस्ट्रॉल (मोम जैसा वसा पदार्थ) की मात्रा।",
            "purpose": "हृदय और रक्त वाहिकाओं के लिपिड संतुलन के आकलन का हिस्सा।"
        }
    },
    {
        "term": "HDL Cholesterol",
        "aliases": ["HDL", "High-Density Lipoprotein"],
        "abbreviation": "HDL",
        "full_form": "High-Density Lipoprotein Cholesterol",
        "category": "Lipid Profile",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "aych-dee-el",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Often called 'good' cholesterol because it helps carry excess cholesterol away from blood vessels back to the liver.",
            "purpose": "Evaluates protective cholesterol levels."
        },
        "kn": {
            "meaning": "ರಕ್ತನಾಳಗಳಿಂದ ಹೆಚ್ಚುವರಿ ಕೊಲೆಸ್ಟ್ರಾಲ್ ಅನ್ನು ಯಕೃತ್ತಿಗೆ ಸಾಗಿಸುವುದರಿಂದ ಇದನ್ನು ಸಾಮಾನ್ಯವಾಗಿ 'ಒಳ್ಳೆಯ' ಕೊಲೆಸ್ಟ್ರಾಲ್ ಎನ್ನಲಾಗುತ್ತದೆ.",
            "purpose": "ರಕ್ಷಣಾತ್ಮಕ ಕೊಲೆಸ್ಟ್ರಾಲ್ ಮಟ್ಟವನ್ನು ಅಳೆಯಲು."
        },
        "hi": {
            "meaning": "इसे अक्सर 'अच्छा' कोलेस्ट्रॉल कहा जाता है क्योंकि यह अतिरिक्त कोलेस्ट्रॉल को लिवर तक वापस ले जाने में मदद करता है।",
            "purpose": "सुरक्षात्मक कोलेस्ट्रॉल स्तर का मूल्यांकन करने के लिए।"
        }
    },
    {
        "term": "LDL Cholesterol",
        "aliases": ["LDL", "Low-Density Lipoprotein"],
        "abbreviation": "LDL",
        "full_form": "Low-Density Lipoprotein Cholesterol",
        "category": "Lipid Profile",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "el-dee-el",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Often called 'bad' cholesterol because excess amounts can build up in artery walls.",
            "purpose": "Helps clinicians assess lipid-related cardiovascular risk."
        },
        "kn": {
            "meaning": "ರಕ್ತನಾಳಗಳ ಗೋಡೆಗಳಲ್ಲಿ ಸಂಗ್ರಹವಾಗಬಹುದಾದ ಕಾರಣ ಇದನ್ನು ಸಾಮಾನ್ಯವಾಗಿ 'ಕೆಟ್ಟ' ಕೊಲೆಸ್ಟ್ರಾಲ್ ಎನ್ನಲಾಗುತ್ತದೆ.",
            "purpose": "ಹೃದಯ ಮತ್ತು ರಕ್ತನಾಳಗಳ ಆರೋಗ್ಯ ಮೌಲ್ಯಮಾಪನಕ್ಕೆ."
        },
        "hi": {
            "meaning": "इसे अक्सर 'खराब' कोलेस्ट्रॉल कहा जाता है क्योंकि इसकी अधिकता धमनियों की दीवारों में जमा हो सकती है।",
            "purpose": "हृदय संबंधी जोखिम के आकलन में मदद करता है।"
        }
    },
    {
        "term": "VLDL Cholesterol",
        "aliases": ["VLDL", "Very Low-Density Lipoprotein"],
        "abbreviation": "VLDL",
        "full_form": "Very Low-Density Lipoprotein Cholesterol",
        "category": "Lipid Profile",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "vee-el-dee-el",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A type of lipoprotein that mainly carries triglycerides through the bloodstream.",
            "purpose": "Included in lipid profiles to understand fat transport in blood."
        },
        "kn": {
            "meaning": "ರಕ್ತದಲ್ಲಿ ಟ್ರೈಗ್ಲಿಸರೈಡ್‌ಗಳನ್ನು ಸಾಗಿಸುವ ಲಿಪೊಪ್ರೋಟೀನ್‌ನ ಒಂದು ವಿಧ.",
            "purpose": "ರಕ್ತದಲ್ಲಿನ ಕೊಬ್ಬಿನ ಸಾಗಣೆಯನ್ನು ತಿಳಿಯಲು."
        },
        "hi": {
            "meaning": "एक प्रकार का लिपोप्रोटीन जो मुख्य रूप से रक्त में ट्राइग्लिसराइड्स ले जाता है।",
            "purpose": "रक्त में वसा परिवहन को समझने के लिए लिपिड प्रोफाइल में शामिल।"
        }
    },
    {
        "term": "Triglycerides",
        "aliases": ["Triglyceride", "TG", "TGL"],
        "abbreviation": "TG",
        "full_form": "Triglycerides",
        "category": "Lipid Profile",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "try-glis-uh-rydz",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A common type of fat in the blood used to store extra energy from food.",
            "purpose": "Checks blood fat levels alongside cholesterol."
        },
        "kn": {
            "meaning": "ಆಹಾರದಿಂದ ಬರುವ ಹೆಚ್ಚುವರಿ ಶಕ್ತಿಯನ್ನು ಸಂಗ್ರಹಿಸಲು ರಕ್ತದಲ್ಲಿರುವ ಒಂದು ಸಾಮಾನ್ಯ ಕೊಬ್ಬು.",
            "purpose": "ಕೊಲೆಸ್ಟ್ರಾಲ್ ಜೊತೆಗೆ ರಕ್ತದಲ್ಲಿನ ಕೊಬ್ಬಿನ ಮಟ್ಟವನ್ನು ಪರೀಕ್ಷಿಸಲು."
        },
        "hi": {
            "meaning": "रक्त में पाया जाने वाला एक सामान्य प्रकार का वसा जो भोजन से अतिरिक्त ऊर्जा संग्रहीत करता है।",
            "purpose": "कोलेस्ट्रॉल के साथ रक्त वसा के स्तर की जांच के लिए।"
        }
    },
    {
        "term": "Creatinine",
        "aliases": ["Serum Creatinine", "SCr"],
        "abbreviation": "Cr",
        "full_form": "Serum Creatinine",
        "category": "Kidney Function",
        "body_system": "Kidneys & Urinary System",
        "pronunciation": "kree-at-uh-neen",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A normal waste product from muscle breakdown that healthy kidneys filter out of the blood.",
            "purpose": "A key marker used to evaluate how well the kidneys are filtering."
        },
        "kn": {
            "meaning": "ಸ್ನಾಯುಗಳ ಚಟುವಟಿಕೆಯಿಂದ ಉಂಟಾಗುವ ತ್ಯಾಜ್ಯ ಪದಾರ್ಥ, ಇದನ್ನು ಆರೋಗ್ಯಕರ ಮೂತ್ರಪಿಂಡಗಳು ರಕ್ತದಿಂದ ಶೋಧಿಸುತ್ತವೆ.",
            "purpose": "ಮೂತ್ರಪಿಂಡಗಳ ಶೋಧನೆ ಕಾರ್ಯಕ್ಷಮತೆಯನ್ನು ಅಳೆಯಲು."
        },
        "hi": {
            "meaning": "मांसपेशियों के टूटने से बनने वाला एक सामान्य अपशिष्ट उत्पाद जिसे स्वस्थ गुर्दे रक्त से छानकर बाहर निकालते हैं।",
            "purpose": "गुर्दे की कार्यप्रणाली की जांच करने का एक प्रमुख संकेतक।"
        }
    },
    {
        "term": "Blood Urea",
        "aliases": ["Urea", "BUN", "Blood Urea Nitrogen"],
        "abbreviation": "BUN / Urea",
        "full_form": "Blood Urea / Blood Urea Nitrogen",
        "category": "Kidney Function",
        "body_system": "Kidneys & Urinary System",
        "pronunciation": "yoo-ree-uh",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A waste product formed when the liver breaks down protein, then cleared from the blood by the kidneys.",
            "purpose": "Assesses kidney filtration and hydration levels."
        },
        "kn": {
            "meaning": "ಪ್ರೋಟೀನ್ ವಿಭಜನೆಯಿಂದ ಯಕೃತ್ತಿನಲ್ಲಿ ಉಂಟಾಗಿ ಮೂತ್ರಪಿಂಡಗಳ ಮೂಲಕ ಹೊರಹಾಕಲ್ಪಡುವ ತ್ಯಾಜ್ಯ ಪದಾರ್ಥ.",
            "purpose": "ಮೂತ್ರಪಿಂಡಗಳ ಕಾರ್ಯಕ್ಷಮತೆ ಮತ್ತು ದೇಹದ ನೀರಿನ ಮಟ್ಟವನ್ನು ತಿಳಿಯಲು."
        },
        "hi": {
            "meaning": "प्रोटीन के टूटने से बनने वाला अपशिष्ट उत्पाद जिसे गुर्दे रक्त से साफ करते हैं।",
            "purpose": "गुर्दे की छानने की क्षमता और जलयोजन स्तर का आकलन करने के लिए।"
        }
    },
    {
        "term": "Uric Acid",
        "aliases": ["Serum Uric Acid", "Urate"],
        "abbreviation": "UA",
        "full_form": "Serum Uric Acid",
        "category": "Kidney Function",
        "body_system": "Kidneys & Urinary System",
        "pronunciation": "yoor-ik as-id",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A waste product produced when the body breaks down purines found in certain foods and cells.",
            "purpose": "Helps check for gout risk or kidney stone factors."
        },
        "kn": {
            "meaning": "ಕೆಲವು ಆಹಾರಗಳು ಮತ್ತು ಕಣಗಳಲ್ಲಿನ ಪ್ಯೂರಿನ್‌ಗಳನ್ನು ದೇಹವು ವಿಭಜಿಸಿದಾಗ ಉಂಟಾಗುವ ತ್ಯಾಜ್ಯ ಪದಾರ್ಥ.",
            "purpose": "ಸಂಧಿವಾತ (ಗೌಟ್) ಅಥವಾ ಮೂತ್ರಪಿಂಡದ ಕಲ್ಲುಗಳ ಸಾಧ್ಯತೆಯನ್ನು ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "शरीर द्वारा प्यूरीन के टूटने पर बनने वाला एक अपशिष्ट पदार्थ।",
            "purpose": "गाउट या गुर्दे की पथरी से जुड़े कारकों की जांच के लिए।"
        }
    },
    {
        "term": "eGFR",
        "aliases": ["Estimated Glomerular Filtration Rate", "GFR"],
        "abbreviation": "eGFR",
        "full_form": "Estimated Glomerular Filtration Rate",
        "category": "Kidney Function",
        "body_system": "Kidneys & Urinary System",
        "pronunciation": "ee-jee-ef-ar",
        "source": "NIDDK (NIH)",
        "en": {
            "meaning": "An estimate of how much blood the kidneys filter per minute, calculated from creatinine, age, and sex.",
            "purpose": "Assesses overall kidney filtering function."
        },
        "kn": {
            "meaning": "ಮೂತ್ರಪಿಂಡಗಳು ಪ್ರತಿ ನಿಮಿಷಕ್ಕೆ ಎಷ್ಟು ರಕ್ತವನ್ನು ಶೋಧಿಸುತ್ತವೆ ಎಂಬುದರ ಅಂದಾಜು ಅಳತೆ.",
            "purpose": "ಮೂತ್ರಪಿಂಡಗಳ ಒಟ್ಟು ಶೋಧನೆ ಸಾಮರ್ಥ್ಯವನ್ನು ಅಳೆಯಲು."
        },
        "hi": {
            "meaning": "यह अनुमान लगाता है कि गुर्दे प्रति मिनट कितना रक्त छानते हैं।",
            "purpose": "गुर्दे की समग्र कार्यक्षमता का आकलन करने के लिए।"
        }
    },
    {
        "term": "Sodium",
        "aliases": ["Serum Sodium", "Na", "Na+"],
        "abbreviation": "Na",
        "full_form": "Serum Sodium",
        "category": "Electrolytes",
        "body_system": "Kidneys & Urinary System",
        "pronunciation": "soh-dee-um",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "An essential electrolyte that helps balance body fluids and supports nerve and muscle function.",
            "purpose": "Checks fluid balance and electrolyte status."
        },
        "kn": {
            "meaning": "ದೇಹದ ದ್ರವ ಸಮತೋಲನ, ನರಗಳು ಮತ್ತು ಸ್ನಾಯುಗಳ ಕಾರ್ಯಕ್ಕೆ ಸಹಾಯ ಮಾಡುವ ಪ್ರಮುಖ ಎಲೆಕ್ಟ್ರೋಲೈಟ್.",
            "purpose": "ದೇಹದ ದ್ರವ ಮತ್ತು ಲವಣಾಂಶಗಳ ಸಮತೋಲನವನ್ನು ಪರೀಕ್ಷಿಸಲು."
        },
        "hi": {
            "meaning": "एक आवश्यक इलेक्ट्रोलाइट जो शरीर के तरल पदार्थों के संतुलन तथा नसों और मांसपेशियों के काम में मदद करता है।",
            "purpose": "तरल और इलेक्ट्रोलाइट संतुलन की जांच के लिए।"
        }
    },
    {
        "term": "Potassium",
        "aliases": ["Serum Potassium", "K", "K+"],
        "abbreviation": "K",
        "full_form": "Serum Potassium",
        "category": "Electrolytes",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "puh-tas-ee-um",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "An electrolyte vital for normal heart rhythm, nerve signals, and muscle contractions.",
            "purpose": "Monitors electrolyte balance, especially with kidney or blood pressure evaluations."
        },
        "kn": {
            "meaning": "ಹೃದಯದ ಬಡಿತ, ನರಗಳ ಸಂಕೇತಗಳು ಮತ್ತು ಸ್ನಾಯುಗಳ ಚಲನೆಗೆ ಅತ್ಯಗತ್ಯವಾದ ಎಲೆಕ್ಟ್ರೋಲೈಟ್.",
            "purpose": "ಹೃದಯ ಮತ್ತು ಮೂತ್ರಪಿಂಡದ ಆರೋಗ್ಯಕ್ಕೆ ಸಂಬಂಧಿಸಿದ ಲವಣಾಂಶವನ್ನು ಪರೀಕ್ಷಿಸಲು."
        },
        "hi": {
            "meaning": "हृदय की लय, तंत्रिका संकेतों और मांसपेशियों के संकुचन के लिए आवश्यक इलेक्ट्रोलाइट।",
            "purpose": "इलेक्ट्रोलाइट संतुलन की निगरानी के लिए।"
        }
    },
    {
        "term": "Chloride",
        "aliases": ["Serum Chloride", "Cl", "Cl-"],
        "abbreviation": "Cl",
        "full_form": "Serum Chloride",
        "category": "Electrolytes",
        "body_system": "Kidneys & Urinary System",
        "pronunciation": "klor-ide",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "An electrolyte that works with sodium to maintain fluid and acid-base balance in the body.",
            "purpose": "Evaluated alongside other electrolytes to assess hydration and pH balance."
        },
        "kn": {
            "meaning": "ದೇಹದಲ್ಲಿ ದ್ರವ ಮತ್ತು ಆಮ್ಲ-ಕ್ಷಾರ ಸಮತೋಲನವನ್ನು ಕಾಪಾಡಲು ಸೋಡಿಯಂ ಜೊತೆ ಕೆಲಸ ಮಾಡುವ ಎಲೆಕ್ಟ್ರೋಲೈಟ್.",
            "purpose": "ಇತರ ಎಲೆಕ್ಟ್ರೋಲೈಟ್‌ಗಳೊಂದಿಗೆ ದ್ರವ ಸಮತೋಲನವನ್ನು ಅಳೆಯಲು."
        },
        "hi": {
            "meaning": "एक इलेक्ट्रोलाइट जो शरीर में तरल और अम्ल-क्षार संतुलन बनाए रखने के लिए सोडियम के साथ काम करता है।",
            "purpose": "हाइड्रेशन और पीएच संतुलन का आकलन करने के लिए।"
        }
    },
    {
        "term": "Total Bilirubin",
        "aliases": ["Bilirubin", "Bilirubin Total", "T. Bilirubin"],
        "abbreviation": "TBIL",
        "full_form": "Total Bilirubin",
        "category": "Liver Function",
        "body_system": "Liver & Digestive System",
        "pronunciation": "bil-ih-roo-bin",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A yellowish pigment formed when old red blood cells break down; processed by the liver.",
            "purpose": "Evaluates liver processing and helps investigate jaundice."
        },
        "kn": {
            "meaning": "ಹಳೆಯ ಕೆಂಪು ರಕ್ತ ಕಣಗಳು ವಿಭಜನೆಯಾದಾಗ ಉಂಟಾಗುವ ಮತ್ತು ಯಕೃತ್ತಿನಿಂದ ಸಂಸ್ಕರಿಸಲ್ಪಡುವ ಹಳದಿ ವರ್ಣದ್ರವ್ಯ.",
            "purpose": "ಯಕೃತ್ತಿನ ಕಾರ್ಯಕ್ಷಮತೆ ಮತ್ತು ಕಾಮಾಲೆಯನ್ನು ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "पुरानी लाल रक्त कोशिकाओं के टूटने से बनने वाला पीला रंगद्रव्य, जिसे लिवर संसाधित करता है।",
            "purpose": "लिवर की कार्यप्रणाली और पीलिया की जांच करने के लिए।"
        }
    },
    {
        "term": "Direct Bilirubin",
        "aliases": ["Conjugated Bilirubin", "Bilirubin Direct"],
        "abbreviation": "DBIL",
        "full_form": "Direct (Conjugated) Bilirubin",
        "category": "Liver Function",
        "body_system": "Liver & Digestive System",
        "pronunciation": "duh-rekt bil-ih-roo-bin",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "The form of bilirubin that has already been processed by the liver for removal in bile.",
            "purpose": "Helps distinguish liver/bile duct causes from blood breakdown causes of high bilirubin."
        },
        "kn": {
            "meaning": "ಯಕೃತ್ತಿನಿಂದ ಈಗಾಗಲೇ ಸಂಸ್ಕರಿಸಲ್ಪಟ್ಟ ಬಿಲಿರುಬಿನ್ ರೂಪ.",
            "purpose": "ಬಿಲಿರುಬಿನ್ ಹೆಚ್ಚಳದ ಕಾರಣವನ್ನು ಯಕೃತ್ತು ಅಥವಾ ಪಿತ್ತನಾಳದಿಂದ ಬೇರ್ಪಡಿಸಿ ತಿಳಿಯಲು."
        },
        "hi": {
            "meaning": "बिलीरुबिन का वह रूप जिसे लिवर पहले ही पित्त के माध्यम से बाहर निकालने के लिए संसाधित कर चुका है।",
            "purpose": "उच्च बिलीरुबिन के कारणों में अंतर करने के लिए।"
        }
    },
    {
        "term": "Indirect Bilirubin",
        "aliases": ["Unconjugated Bilirubin", "Bilirubin Indirect"],
        "abbreviation": "IBIL",
        "full_form": "Indirect (Unconjugated) Bilirubin",
        "category": "Liver Function",
        "body_system": "Liver & Digestive System",
        "pronunciation": "in-duh-rekt bil-ih-roo-bin",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Bilirubin traveling in the blood before being processed by the liver.",
            "purpose": "Helps evaluate red blood cell turnover and liver uptake."
        },
        "kn": {
            "meaning": "ಯಕೃತ್ತಿನಲ್ಲಿ ಸಂಸ್ಕರಿಸಲ್ಪಡುವ ಮೊದಲು ರಕ್ತದಲ್ಲಿರುವ ಬಿಲಿರುಬಿನ್ ರೂಪ.",
            "purpose": "ರಕ್ತ ಕಣಗಳ ವಿಭಜನೆ ಮತ್ತು ಯಕೃತ್ತಿನ ಕಾರ್ಯವನ್ನು ಅಳೆಯಲು."
        },
        "hi": {
            "meaning": "लिवर द्वारा संसाधित होने से पहले रक्त में घूमने वाला बिलीरुबिन।",
            "purpose": "लाल रक्त कोशिकाओं के टूटने और लिवर के कार्य का आकलन करने के लिए।"
        }
    },
    {
        "term": "ALT (SGPT)",
        "aliases": ["ALT", "SGPT", "Alanine Aminotransferase", "Alanine Transaminase"],
        "abbreviation": "ALT / SGPT",
        "full_form": "Alanine Aminotransferase",
        "category": "Liver Function",
        "body_system": "Liver & Digestive System",
        "pronunciation": "ay-el-tee",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "An enzyme found mainly in liver cells; blood levels can rise when liver cells are irritated or stressed.",
            "purpose": "Commonly used to check liver cell health."
        },
        "kn": {
            "meaning": "ಮುಖ್ಯವಾಗಿ ಯಕೃತ್ತಿನ ಕಣಗಳಲ್ಲಿ ಕಂಡುಬರುವ ಕಿಣ್ವ; ಯಕೃತ್ತಿನ ಕಣಗಳಿಗೆ ಒತ್ತಡವಾದಾಗ ರಕ್ತದಲ್ಲಿ ಇದರ ಮಟ್ಟ ಹೆಚ್ಚಾಗಬಹುದು.",
            "purpose": "ಯಕೃತ್ತಿನ ಆರೋಗ್ಯವನ್ನು ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "मुख्य रूप से लिवर की कोशिकाओं में पाया जाने वाला एंजाइम; लिवर की कोशिकाओं में तनाव होने पर रक्त में इसका स्तर बढ़ सकता है।",
            "purpose": "लिवर कोशिकाओं के स्वास्थ्य की जांच के लिए।"
        }
    },
    {
        "term": "AST (SGOT)",
        "aliases": ["AST", "SGOT", "Aspartate Aminotransferase", "Aspartate Transaminase"],
        "abbreviation": "AST / SGOT",
        "full_form": "Aspartate Aminotransferase",
        "category": "Liver Function",
        "body_system": "Liver & Digestive System",
        "pronunciation": "ay-es-tee",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "An enzyme present in the liver, heart, and muscles that can enter the bloodstream if tissues are stressed.",
            "purpose": "Evaluated with ALT to assess liver and muscle health."
        },
        "kn": {
            "meaning": "ಯಕೃತ್ತು, ಹೃದಯ ಮತ್ತು ಸ್ನಾಯುಗಳಲ್ಲಿ ಕಂಡುಬರುವ ಕಿಣ್ವ.",
            "purpose": "ಯಕೃತ್ತು ಮತ್ತು ಸ್ನಾಯುಗಳ ಆರೋಗ್ಯವನ್ನು ALT ಜೊತೆಗೆ ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "लिवर, हृदय और मांसपेशियों में मौजूद एक एंजाइम।",
            "purpose": "लिवर और मांसपेशियों के स्वास्थ्य का मूल्यांकन करने के लिए ALT के साथ जांच की जाती है।"
        }
    },
    {
        "term": "Alkaline Phosphatase",
        "aliases": ["ALP", "Alk Phos"],
        "abbreviation": "ALP",
        "full_form": "Alkaline Phosphatase",
        "category": "Liver Function",
        "body_system": "Liver & Digestive System",
        "pronunciation": "al-kuh-line fos-fuh-tayz",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "An enzyme found mainly in the liver, bile ducts, and bones.",
            "purpose": "Helps evaluate bile duct flow and bone activity."
        },
        "kn": {
            "meaning": "ಮುಖ್ಯವಾಗಿ ಯಕೃತ್ತು, ಪಿತ್ತನಾಳ ಮತ್ತು ಮೂಳೆಗಳಲ್ಲಿ ಕಂಡುಬರುವ ಕಿಣ್ವ.",
            "purpose": "ಪಿತ್ತನಾಳ ಮತ್ತು ಮೂಳೆಗಳ ಚಟುವಟಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "मुख्य रूप से लिवर, पित्त नलिकाओं और हड्डियों में पाया जाने वाला एंजाइम।",
            "purpose": "पित्त नली के प्रवाह और हड्डी की गतिविधि का मूल्यांकन करने के लिए।"
        }
    },
    {
        "term": "Gamma-Glutamyl Transferase",
        "aliases": ["GGT", "GGTP"],
        "abbreviation": "GGT",
        "full_form": "Gamma-Glutamyl Transferase",
        "category": "Liver Function",
        "body_system": "Liver & Digestive System",
        "pronunciation": "jee-jee-tee",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A liver and bile duct enzyme that helps clarify whether an elevated ALP comes from the liver or bones.",
            "purpose": "Supports assessment of bile duct and liver function."
        },
        "kn": {
            "meaning": "ಯಕೃತ್ತು ಮತ್ತು ಪಿತ್ತನಾಳಗಳಲ್ಲಿ ಕಂಡುಬರುವ ಕಿಣ್ವ.",
            "purpose": "ಪಿತ್ತನಾಳ ಮತ್ತು ಯಕೃತ್ತಿನ ಕಾರ್ಯವನ್ನು ತಿಳಿಯಲು."
        },
        "hi": {
            "meaning": "एक लिवर और पित्त नली एंजाइम जो यह स्पष्ट करने में मदद करता है कि बढ़ा हुआ ALP लिवर से है या हड्डियों से।",
            "purpose": "पित्त नली और लिवर के कार्य का आकलन करने में मदद करता है।"
        }
    },
    {
        "term": "Albumin",
        "aliases": ["Serum Albumin", "ALB"],
        "abbreviation": "ALB",
        "full_form": "Serum Albumin",
        "category": "Liver Function",
        "body_system": "Liver & Digestive System",
        "pronunciation": "al-byoo-min",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "The main protein made by the liver that keeps fluid inside blood vessels and carries nutrients.",
            "purpose": "Checks liver protein production, nutrition, and kidney protein loss."
        },
        "kn": {
            "meaning": "ಯಕೃತ್ತು ತಯಾರಿಸುವ ಪ್ರಮುಖ ಪ್ರೋಟೀನ್, ಇದು ರಕ್ತನಾಳಗಳಲ್ಲಿ ದ್ರವವನ್ನು ಹಿಡಿದಿಡಲು ಸಹಾಯ ಮಾಡುತ್ತದೆ.",
            "purpose": "ಯಕೃತ್ತಿನ ಪ್ರೋಟೀನ್ ಉತ್ಪಾದನೆ ಮತ್ತು ಪೌಷ್ಟಿಕಾಂಶವನ್ನು ಅಳೆಯಲು."
        },
        "hi": {
            "meaning": "लिवर द्वारा बनाया जाने वाला मुख्य प्रोटीन जो रक्त वाहिकाओं के भीतर तरल को बनाए रखता है।",
            "purpose": "लिवर प्रोटीन उत्पादन और पोषण की जांच के लिए।"
        }
    },
    {
        "term": "Total Protein",
        "aliases": ["Serum Total Protein", "Protein Total"],
        "abbreviation": "TP",
        "full_form": "Total Serum Protein",
        "category": "Liver Function",
        "body_system": "Liver & Digestive System",
        "pronunciation": "toh-tul proh-teen",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "The combined amount of albumin and globulin proteins in the blood.",
            "purpose": "Provides an overview of nutritional status, liver synthesis, and immune proteins."
        },
        "kn": {
            "meaning": "ರಕ್ತದಲ್ಲಿರುವ ಅಲ್ಬುಮಿನ್ ಮತ್ತು ಗ್ಲೋಬ್ಯುಲಿನ್ ಪ್ರೋಟೀನ್‌ಗಳ ಒಟ್ಟು ಪ್ರಮಾಣ.",
            "purpose": "ಪೌಷ್ಟಿಕಾಂಶ ಮತ್ತು ಯಕೃತ್ತಿನ ಕಾರ್ಯವನ್ನು ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "रक्त में एल्ब्यूमिन और ग्लोब्युलिन प्रोटीन की संयुक्त मात्रा।",
            "purpose": "पोषण की स्थिति और लिवर के कार्य का अवलोकन करने के लिए।"
        }
    },
    {
        "term": "Globulin",
        "aliases": ["Serum Globulin"],
        "abbreviation": "GLOB",
        "full_form": "Serum Globulin",
        "category": "Liver Function",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "glob-yoo-lin",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A group of blood proteins involved in immune defense and transporting substances.",
            "purpose": "Evaluated with albumin to assess immune and liver protein balance."
        },
        "kn": {
            "meaning": "ರೋಗನಿರೋಧಕ ರಕ್ಷಣೆ ಮತ್ತು ಪೋಷಕಾಂಶಗಳ ಸಾಗಣೆಯಲ್ಲಿ ತೊಡಗಿರುವ ರಕ್ತದ ಪ್ರೋಟೀನ್‌ಗಳು.",
            "purpose": "ರೋಗನಿರೋಧಕ ಶಕ್ತಿ ಮತ್ತು ಪ್ರೋಟೀನ್ ಸಮತೋಲನವನ್ನು ಅಳೆಯಲು."
        },
        "hi": {
            "meaning": "प्रतिरक्षा सुरक्षा और पदार्थों के परिवहन में शामिल रक्त प्रोटीन का एक समूह।",
            "purpose": "प्रतिरक्षा और लिवर प्रोटीन संतुलन का आकलन करने के लिए।"
        }
    },
    {
        "term": "Thyroid Stimulating Hormone",
        "aliases": ["TSH", "Thyrotropin"],
        "abbreviation": "TSH",
        "full_form": "Thyroid Stimulating Hormone",
        "category": "Thyroid Profile",
        "body_system": "Thyroid & Endocrine",
        "pronunciation": "tee-es-aych",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A hormone from the pituitary gland that signals the thyroid gland to produce thyroid hormones.",
            "purpose": "Primary screening test for underactive or overactive thyroid function."
        },
        "kn": {
            "meaning": "ಥೈರಾಯ್ಡ್ ಗ್ರಂಥಿಗೆ ಹಾರ್ಮೋನ್‌ಗಳನ್ನು ಉತ್ಪಾದಿಸಲು ಸೂಚಿಸುವ ಪಿಟ್ಯುಟರಿ ಗ್ರಂಥಿಯ ಹಾರ್ಮೋನ್.",
            "purpose": "ಥೈರಾಯ್ಡ್ ಗ್ರಂಥಿಯ ಕಾರ್ಯಕ್ಷಮತೆಯನ್ನು ಪರೀಕ್ಷಿಸುವ ಪ್ರಮುಖ ಪರೀಕ್ಷೆ."
        },
        "hi": {
            "meaning": "पिट्यूटरी ग्रंथि से निकलने वाला एक हार्मोन जो थायरॉयड ग्रंथि को हार्मोन बनाने का संकेत देता है।",
            "purpose": "थायरॉयड ग्रंथि की सक्रियता की जांच के लिए मुख्य परीक्षण।"
        }
    },
    {
        "term": "Triiodothyronine (T3)",
        "aliases": ["T3", "Total T3", "Free T3", "FT3"],
        "abbreviation": "T3 / FT3",
        "full_form": "Triiodothyronine",
        "category": "Thyroid Profile",
        "body_system": "Thyroid & Endocrine",
        "pronunciation": "tee-three",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "An active thyroid hormone that helps regulate metabolism, energy, and heart rate.",
            "purpose": "Evaluated alongside TSH and T4 to assess thyroid hormone levels."
        },
        "kn": {
            "meaning": "ದೇಹದ ಚಯಾಪಚಯ ಕ್ರಿಯೆ, ಶಕ್ತಿ ಮತ್ತು ಹೃದಯ ಬಡಿತವನ್ನು ನಿಯಂತ್ರಿಸುವ ಸಕ್ರಿಯ ಥೈರಾಯ್ಡ್ ಹಾರ್ಮೋನ್.",
            "purpose": "ಥೈರಾಯ್ಡ್ ಹಾರ್ಮೋನ್ ಮಟ್ಟವನ್ನು ಅಳೆಯಲು."
        },
        "hi": {
            "meaning": "एक सक्रिय थायरॉयड हार्मोन जो चयापचय, ऊर्जा और हृदय गति को नियंत्रित करने में मदद करता है।",
            "purpose": "थायरॉयड हार्मोन के स्तर का आकलन करने के लिए।"
        }
    },
    {
        "term": "Thyroxine (T4)",
        "aliases": ["T4", "Total T4", "Free T4", "FT4"],
        "abbreviation": "T4 / FT4",
        "full_form": "Thyroxine",
        "category": "Thyroid Profile",
        "body_system": "Thyroid & Endocrine",
        "pronunciation": "tee-for",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "The main hormone produced by the thyroid gland, controlling how the body uses energy.",
            "purpose": "Used with TSH to confirm whether thyroid hormone output is balanced."
        },
        "kn": {
            "meaning": "ಥೈರಾಯ್ಡ್ ಗ್ರಂಥಿ ಉತ್ಪಾದಿಸುವ ಮುಖ್ಯ ಹಾರ್ಮೋನ್, ಇದು ದೇಹದ ಶಕ್ತಿಯ ಬಳಕೆಯನ್ನು ನಿಯಂತ್ರಿಸುತ್ತದೆ.",
            "purpose": "ಥೈರಾಯ್ಡ್ ಗ್ರಂಥಿಯ ಹಾರ್ಮೋನ್ ಉತ್ಪಾದನೆಯನ್ನು ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "थायरॉयड ग्रंथि द्वारा निर्मित मुख्य हार्मोन, जो शरीर में ऊर्जा के उपयोग को नियंत्रित करता है।",
            "purpose": "थायरॉयड हार्मोन संतुलन की पुष्टि करने के लिए TSH के साथ उपयोग किया जाता है।"
        }
    },
    {
        "term": "Vitamin D (25-Hydroxy)",
        "aliases": ["Vitamin D", "25-OH Vitamin D", "Vit D", "25-Hydroxyvitamin D"],
        "abbreviation": "Vit D",
        "full_form": "25-Hydroxyvitamin D",
        "category": "Vitamins & Minerals",
        "body_system": "Skeletal System",
        "pronunciation": "vy-tuh-min dee",
        "source": "ODS (NIH)",
        "en": {
            "meaning": "A vitamin essential for calcium absorption, strong bones, and immune function.",
            "purpose": "Checks for Vitamin D deficiency or insufficiency."
        },
        "kn": {
            "meaning": "ಕ್ಯಾಲ್ಸಿಯಂ ಹೀರಿಕೊಳ್ಳುವಿಕೆ, ಬಲವಾದ ಮೂಳೆಗಳು ಮತ್ತು ರೋಗನಿರೋಧಕ ಶಕ್ತಿಗೆ ಅಗತ್ಯವಾದ ವಿಟಮಿನ್.",
            "purpose": "ವಿಟಮಿನ್ ಡಿ ಕೊರತೆಯನ್ನು ಪರೀಕ್ಷಿಸಲು."
        },
        "hi": {
            "meaning": "कैल्शियम के अवशोषण, मजबूत हड्डियों और प्रतिरक्षा कार्य के लिए आवश्यक विटामिन।",
            "purpose": "विटामिन डी की कमी की जांच करने के लिए।"
        }
    },
    {
        "term": "Vitamin B12",
        "aliases": ["Vit B12", "Cobalamin", "Cyanocobalamin"],
        "abbreviation": "Vit B12",
        "full_form": "Vitamin B12 (Cobalamin)",
        "category": "Vitamins & Minerals",
        "body_system": "Brain & Nervous System",
        "pronunciation": "vy-tuh-min bee-twelv",
        "source": "ODS (NIH)",
        "en": {
            "meaning": "A nutrient needed for healthy nerve function, DNA production, and red blood cell formation.",
            "purpose": "Screens for B12 deficiency, which can affect energy, blood counts, and nerves."
        },
        "kn": {
            "meaning": "ಆರೋಗ್ಯಕರ ನರಗಳ ಕಾರ್ಯ, ಡಿಎನ್‌ಎ ಮತ್ತು ಕೆಂಪು ರಕ್ತ ಕಣಗಳ ನಿರ್ಮಾಣಕ್ಕೆ ಅಗತ್ಯವಾದ ಪೋಷಕಾಂಶ.",
            "purpose": "ಬಿ12 ಕೊರತೆ ಮತ್ತು ರಕ್ತಹೀನತೆಯನ್ನು ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "स्वस्थ तंत्रिका कार्य, डीएनए निर्माण और लाल रक्त कोशिकाओं के लिए आवश्यक पोषक तत्व।",
            "purpose": "विटामिन बी12 की कमी की जांच के लिए।"
        }
    },
    {
        "term": "Ferritin",
        "aliases": ["Serum Ferritin"],
        "abbreviation": "FERR",
        "full_form": "Serum Ferritin",
        "category": "Vitamins & Minerals",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "fer-ih-tin",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A blood protein that stores iron inside cells.",
            "purpose": "Shows the body's stored iron reserves."
        },
        "kn": {
            "meaning": "ಕಣಗಳ ಒಳಗೆ ಕಬ್ಬಿಣಾಂಶವನ್ನು ಸಂಗ್ರಹಿಸುವ ರಕ್ತದ ಪ್ರೋಟೀನ್.",
            "purpose": "ದೇಹದಲ್ಲಿನ ಕಬ್ಬಿಣಾಂಶದ ಸಂಗ್ರಹವನ್ನು ಅಳೆಯಲು."
        },
        "hi": {
            "meaning": "एक रक्त प्रोटीन जो कोशिकाओं के भीतर आयरन को संग्रहीत करता है।",
            "purpose": "शरीर में संग्रहीत आयरन के भंडार को दर्शाता है।"
        }
    },
    {
        "term": "Calcium",
        "aliases": ["Serum Calcium", "Ca"],
        "abbreviation": "Ca",
        "full_form": "Serum Calcium",
        "category": "Vitamins & Minerals",
        "body_system": "Skeletal System",
        "pronunciation": "kal-see-um",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A mineral important for strong bones and teeth as well as heart, muscle, and nerve signaling.",
            "purpose": "Evaluates mineral balance and bone or parathyroid health."
        },
        "kn": {
            "meaning": "ಬಲವಾದ ಮೂಳೆಗಳು, ಹಲ್ಲುಗಳು, ಹೃದಯ ಮತ್ತು ನರಗಳ ಕಾರ್ಯಕ್ಕೆ ಅಗತ್ಯವಾದ ಖನಿಜ.",
            "purpose": "ಮೂಳೆ ಮತ್ತು ಖನಿಜ ಸಮತೋಲನವನ್ನು ಪರೀಕ್ಷಿಸಲು."
        },
        "hi": {
            "meaning": "मजबूत हड्डियों, दांतों, हृदय, मांसपेशियों और नसों के संकेतों के लिए महत्वपूर्ण खनिज।",
            "purpose": "खनिज संतुलन और हड्डी के स्वास्थ्य का मूल्यांकन करने के लिए।"
        }
    },
    {
        "term": "C-Reactive Protein",
        "aliases": ["CRP", "hs-CRP"],
        "abbreviation": "CRP",
        "full_form": "C-Reactive Protein",
        "category": "Inflammation",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "see-ree-ak-tiv proh-teen",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A protein produced by the liver whose blood levels rise in response to inflammation.",
            "purpose": "Detects general inflammation or infection in the body."
        },
        "kn": {
            "meaning": "ದೇಹದಲ್ಲಿ ಉರಿಯೂತ ಉಂಟಾದಾಗ ಯಕೃತ್ತು ಉತ್ಪಾದಿಸುವ ಪ್ರೋಟೀನ್.",
            "purpose": "ದೇಹದಲ್ಲಿನ ಉರಿಯೂತ ಅಥವಾ ಸೋಂಕನ್ನು ಪತ್ತೆಹಚ್ಚಲು."
        },
        "hi": {
            "meaning": "लिवर द्वारा निर्मित एक प्रोटीन जिसका स्तर शरीर में सूजन होने पर बढ़ जाता है।",
            "purpose": "शरीर में सामान्य सूजन या संक्रमण का पता लगाने के लिए।"
        }
    },
    {
        "term": "Hyperglycaemia",
        "aliases": ["Hyperglycemia"],
        "abbreviation": None,
        "full_form": "Hyperglycaemia",
        "category": "Clinical Terminology",
        "body_system": "Endocrine & Metabolic",
        "pronunciation": "hy-per-gly-see-mee-uh",
        "source": "NHS / WHO",
        "en": {
            "meaning": "Blood sugar (glucose) levels are higher than expected.",
            "purpose": "Describes an elevated blood glucose state that clinicians interpret with other tests."
        },
        "kn": {
            "meaning": "ರಕ್ತದಲ್ಲಿನ ಸಕ್ಕರೆ (ಗ್ಲೂಕೋಸ್) ಮಟ್ಟವು ನಿರೀಕ್ಷಿತಕ್ಕಿಂತ ಹೆಚ್ಚಾಗಿರುವ ಸ್ಥಿತಿ.",
            "purpose": "ಹೆಚ್ಚಿನ ರಕ್ತದ ಸಕ್ಕರೆ ಮಟ್ಟವನ್ನು ವಿವರಿಸುವ ವೈದ್ಯಕೀಯ ಪದ."
        },
        "hi": {
            "meaning": "रक्त शर्करा (ग्लूकोज) का स्तर अपेक्षा से अधिक होना।",
            "purpose": "बढ़े हुए रक्त शर्करा स्तर को दर्शाने वाला चिकित्सीय शब्द।"
        }
    },
    {
        "term": "Hypoglycaemia",
        "aliases": ["Hypoglycemia"],
        "abbreviation": None,
        "full_form": "Hypoglycaemia",
        "category": "Clinical Terminology",
        "body_system": "Endocrine & Metabolic",
        "pronunciation": "hy-poh-gly-see-mee-uh",
        "source": "NHS / WHO",
        "en": {
            "meaning": "Blood sugar (glucose) levels are lower than the usual expected range.",
            "purpose": "Describes low blood glucose that may need timely clinical attention."
        },
        "kn": {
            "meaning": "ರಕ್ತದಲ್ಲಿನ ಸಕ್ಕರೆ (ಗ್ಲೂಕೋಸ್) ಮಟ್ಟವು ಸಾಮಾನ್ಯಕ್ಕಿಂತ ಕಡಿಮೆಯಾಗಿರುವ ಸ್ಥಿತಿ.",
            "purpose": "ಕಡಿಮೆ ರಕ್ತದ ಸಕ್ಕರೆ ಮಟ್ಟವನ್ನು ಸೂಚಿಸುವ ಪದ."
        },
        "hi": {
            "meaning": "रक्त शर्करा (ग्लूकोज) का स्तर सामान्य से कम होना।",
            "purpose": "कम रक्त शर्करा स्तर को दर्शाने वाला चिकित्सीय शब्द।"
        }
    },
    {
        "term": "Thrombocytopenia",
        "aliases": [],
        "abbreviation": None,
        "full_form": "Thrombocytopenia",
        "category": "Clinical Terminology",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "throm-boh-sy-tuh-pee-nee-uh",
        "source": "NHLBI (NIH)",
        "en": {
            "meaning": "The number of platelets in the blood is lower than expected.",
            "purpose": "Describes reduced platelet counts that can affect blood clotting."
        },
        "kn": {
            "meaning": "ರಕ್ತದಲ್ಲಿ ಪ್ಲೇಟ್‌ಲೆಟ್‌ಗಳ ಸಂಖ್ಯೆ ನಿರೀಕ್ಷಿತಕ್ಕಿಂತ ಕಡಿಮೆಯಾಗಿರುವ ಸ್ಥಿತಿ.",
            "purpose": "ರಕ್ತ ಹೆಪ್ಪುಗಟ್ಟುವ ಕಣಗಳ ಕೊರತೆಯನ್ನು ವಿವರಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "रक्त में प्लेटलेट्स की संख्या अपेक्षा से कम होना।",
            "purpose": "कम प्लेटलेट स्तर को दर्शाने वाला चिकित्सीय शब्द।"
        }
    },
    {
        "term": "Anaemia",
        "aliases": ["Anemia"],
        "abbreviation": None,
        "full_form": "Anaemia",
        "category": "Clinical Terminology",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "uh-nee-mee-uh",
        "source": "WHO / MedlinePlus",
        "en": {
            "meaning": "A condition where the blood has fewer red blood cells or lower haemoglobin than usual, reducing oxygen delivery.",
            "purpose": "Summary term used when haemoglobin or red cell markers are below expected levels."
        },
        "kn": {
            "meaning": "ರಕ್ತದಲ್ಲಿ ಕೆಂಪು ರಕ್ತ ಕಣಗಳು ಅಥವಾ ಹಿಮೋಗ್ಲೋಬಿನ್ ಸಾಮಾನ್ಯಕ್ಕಿಂತ ಕಡಿಮೆಯಾಗಿರುವ ಸ್ಥಿತಿ (ರಕ್ತಹೀನತೆ).",
            "purpose": "ಕಡಿಮೆ ಹಿಮೋಗ್ಲೋಬಿನ್ ಸ್ಥಿತಿಯನ್ನು ಸೂಚಿಸುವ ವೈದ್ಯಕೀಯ ಪದ."
        },
        "hi": {
            "meaning": "ऐसी स्थिति जिसमें रक्त में लाल रक्त कोशिकाएं या हीमोग्लोबिन सामान्य से कम हो जाता है।",
            "purpose": "कम हीमोग्लोबिन स्थिति को दर्शाने वाला शब्द।"
        }
    },
    {
        "term": "Leukocytosis",
        "aliases": ["Leucocytosis"],
        "abbreviation": None,
        "full_form": "Leukocytosis",
        "category": "Clinical Terminology",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "loo-koh-sy-toh-sis",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A white blood cell count that is higher than the typical reference range, often seen during infection or stress.",
            "purpose": "Describes elevated white blood cell levels."
        },
        "kn": {
            "meaning": "ಬಿಳಿ ರಕ್ತ ಕಣಗಳ ಸಂಖ್ಯೆ ಸಾಮಾನ್ಯಕ್ಕಿಂತ ಹೆಚ್ಚಾಗಿರುವ ಸ್ಥಿತಿ.",
            "purpose": "ಸೋಂಕು ಅಥವಾ ಉರಿಯೂತದ ಸಮಯದಲ್ಲಿ ಕಂಡುಬರುವ ಹೆಚ್ಚಿನ ಬಿಳಿ ರಕ್ತ ಕಣಗಳ ಸೂಚನೆ."
        },
        "hi": {
            "meaning": "श्वेत रक्त कोशिकाओं की संख्या सामान्य से अधिक होना।",
            "purpose": "संक्रमण या सूजन के दौरान बढ़े हुए WBC स्तर को दर्शाता है।"
        }
    },
    {
        "term": "Leukopenia",
        "aliases": ["Leucopenia"],
        "abbreviation": None,
        "full_form": "Leukopenia",
        "category": "Clinical Terminology",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "loo-koh-pee-nee-uh",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A white blood cell count that is lower than the typical reference range.",
            "purpose": "Describes reduced white blood cells."
        },
        "kn": {
            "meaning": "ಬಿಳಿ ರಕ್ತ ಕಣಗಳ ಸಂಖ್ಯೆ ಸಾಮಾನ್ಯಕ್ಕಿಂತ ಕಡಿಮೆಯಾಗಿರುವ ಸ್ಥಿತಿ.",
            "purpose": "ಕಡಿಮೆ ಬಿಳಿ ರಕ್ತ ಕಣಗಳ ಮಟ್ಟವನ್ನು ವಿವರಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "श्वेत रक्त कोशिकाओं की संख्या सामान्य से कम होना।",
            "purpose": "कम WBC स्तर को दर्शाने वाला शब्द।"
        }
    },
    {
        "term": "Dyslipidaemia",
        "aliases": ["Dyslipidemia", "Hyperlipidaemia"],
        "abbreviation": None,
        "full_form": "Dyslipidaemia",
        "category": "Clinical Terminology",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "dis-lip-ih-dee-mee-uh",
        "source": "WHO / NHLBI",
        "en": {
            "meaning": "An imbalance in blood fats (cholesterol or triglycerides) outside typical target ranges.",
            "purpose": "Describes abnormal lipid profile results."
        },
        "kn": {
            "meaning": "ರಕ್ತದಲ್ಲಿನ ಕೊಲೆಸ್ಟ್ರಾಲ್ ಅಥವಾ ಟ್ರೈಗ್ಲಿಸರೈಡ್ ಕೊಬ್ಬುಗಳ ಅಸಮತೋಲನ.",
            "purpose": "ಲಿಪಿಡ್ ಪ್ರೊಫೈಲ್‌ನಲ್ಲಿನ ಅಸಹಜ ಮಟ್ಟಗಳನ್ನು ವಿವರಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "रक्त में कोलेस्ट्रॉल या ट्राइग्लिसराइड्स जैसे वसा का असंतुलन।",
            "purpose": "असामान्य लिपिड प्रोफाइल परिणामों को दर्शाता है।"
        }
    },
    {
        "term": "Hepatomegaly",
        "aliases": ["Enlarged Liver"],
        "abbreviation": None,
        "full_form": "Hepatomegaly",
        "category": "Radiology & Imaging",
        "body_system": "Liver & Digestive System",
        "pronunciation": "hep-uh-toh-meg-uh-lee",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "The liver appears larger than its typical size on physical exam or imaging.",
            "purpose": "Imaging finding describing liver size, interpreted alongside clinical history and liver tests."
        },
        "kn": {
            "meaning": "ಸ್ಕ್ಯಾನ್ ಅಥವಾ ಪರೀಕ್ಷೆಯಲ್ಲಿ ಯಕೃತ್ತು ಸಾಮಾನ್ಯ ಗಾತ್ರಕ್ಕಿಂತ ದೊಡ್ಡದಾಗಿ ಕಾಣಿಸುವುದು.",
            "purpose": "ಯಕೃತ್ತಿನ ಗಾತ್ರವನ್ನು ವಿವರಿಸುವ ಸ್ಕ್ಯಾನ್ ವರದಿ ಪದ."
        },
        "hi": {
            "meaning": "जांच या स्कैन में लिवर का आकार सामान्य से बड़ा दिखाई देना।",
            "purpose": "लिवर के आकार का वर्णन करने वाला इमेजिंग निष्कर्ष।"
        }
    },
    {
        "term": "Hepatic Steatosis",
        "aliases": ["Fatty Liver", "Fatty Infiltration of Liver"],
        "abbreviation": None,
        "full_form": "Hepatic Steatosis (Fatty Liver)",
        "category": "Radiology & Imaging",
        "body_system": "Liver & Digestive System",
        "pronunciation": "heh-pat-ik stee-uh-toh-sis",
        "source": "NIDDK (NIH)",
        "en": {
            "meaning": "Increased fat accumulation within liver cells, commonly described on ultrasound as fatty liver.",
            "purpose": "Common ultrasound finding that doctors review with liver enzymes and lifestyle factors."
        },
        "kn": {
            "meaning": "ಯಕೃತ್ತಿನ ಕಣಗಳಲ್ಲಿ ಹೆಚ್ಚುವರಿ ಕೊಬ್ಬು ಸಂಗ್ರಹವಾಗಿರುವುದು (ಫ್ಯಾಟಿ ಲಿವರ್).",
            "purpose": "ಅಲ್ಟ್ರಾಸೌಂಡ್ ವರದಿಯಲ್ಲಿ ಸಾಮಾನ್ಯವಾಗಿ ಕಂಡುಬರುವ ಅಂಶ."
        },
        "hi": {
            "meaning": "लिवर की कोशिकाओं में अतिरिक्त वसा का जमाव, जिसे आमतौर पर फैटी लिवर कहा जाता है।",
            "purpose": "अल्ट्रासाउंड में दिखने वाला सामान्य निष्कर्ष।"
        }
    },
    {
        "term": "Splenomegaly",
        "aliases": ["Enlarged Spleen"],
        "abbreviation": None,
        "full_form": "Splenomegaly",
        "category": "Radiology & Imaging",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "splee-noh-meg-uh-lee",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "An enlargement of the spleen beyond its usual size.",
            "purpose": "Imaging finding describing spleen size."
        },
        "kn": {
            "meaning": "ಪ್ಲೀಹವು (ಸ್ಪ್ಲೀನ್) ಸಾಮಾನ್ಯ ಗಾತ್ರಕ್ಕಿಂತ ದೊಡ್ಡದಾಗಿರುವುದು.",
            "purpose": "ಅಲ್ಟ್ರಾಸೌಂಡ್ ಅಥವಾ ಸಿಟಿ ವರದಿಯಲ್ಲಿ ಪ್ಲೀಹದ ಗಾತ್ರವನ್ನು ವಿವರಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "प्लीहा (तिल्ली) का सामान्य आकार से बड़ा होना।",
            "purpose": "प्लीहा के आकार का वर्णन करने वाला इमेजिंग निष्कर्ष।"
        }
    },
    {
        "term": "Cholelithiasis",
        "aliases": ["Gallstones", "Gallbladder Calculi"],
        "abbreviation": None,
        "full_form": "Cholelithiasis (Gallstones)",
        "category": "Radiology & Imaging",
        "body_system": "Liver & Digestive System",
        "pronunciation": "koh-lee-lih-thy-uh-sis",
        "source": "NIDDK (NIH)",
        "en": {
            "meaning": "Presence of hardened deposits (gallstones) inside the gallbladder.",
            "purpose": "Ultrasound finding explaining gallbladder shadows or stones."
        },
        "kn": {
            "meaning": "ಪಿತ್ತಕೋಶದ ಒಳಗೆ ಕಲ್ಲುಗಳಿರುವುದು (ಗಾಲ್ ಸ್ಟೋನ್ಸ್).",
            "purpose": "ಪಿತ್ತಕೋಶದ ಅಲ್ಟ್ರಾಸೌಂಡ್ ವರದಿಯಲ್ಲಿ ಕಲ್ಲುಗಳನ್ನು ಸೂಚಿಸುವ ಪದ."
        },
        "hi": {
            "meaning": "पित्ताशय की थैली के अंदर पथरी (गॉलस्टोन) की उपस्थिति।",
            "purpose": "पित्ताशय में पथरी को दर्शाने वाला अल्ट्रासाउंड निष्कर्ष।"
        }
    },
    {
        "term": "Nephrolithiasis",
        "aliases": ["Renal Calculi", "Kidney Stones", "Renal Calculus"],
        "abbreviation": None,
        "full_form": "Nephrolithiasis (Kidney Stones)",
        "category": "Radiology & Imaging",
        "body_system": "Kidneys & Urinary System",
        "pronunciation": "nef-roh-lih-thy-uh-sis",
        "source": "NIDDK (NIH)",
        "en": {
            "meaning": "Presence of small mineral deposits (stones) inside the kidney.",
            "purpose": "Describes kidney stones noted on ultrasound or CT scans."
        },
        "kn": {
            "meaning": "ಮೂತ್ರಪಿಂಡದಲ್ಲಿ ಸಣ್ಣ ಖನಿಜ ಕಲ್ಲುಗಳಿರುವುದು.",
            "purpose": "ಮೂತ್ರಪಿಂಡದ ಕಲ್ಲುಗಳನ್ನು ಸೂಚಿಸುವ ಸ್ಕ್ಯಾನ್ ಪದ."
        },
        "hi": {
            "meaning": "गुर्दे के अंदर खनिज के छोटे जमाव (पथरी) की उपस्थिति।",
            "purpose": "स्कैन में गुर्दे की पथरी का वर्णन करता है।"
        }
    },
    {
        "term": "Hydronephrosis",
        "aliases": ["Pelvicalyceal Dilatation"],
        "abbreviation": None,
        "full_form": "Hydronephrosis",
        "category": "Radiology & Imaging",
        "body_system": "Kidneys & Urinary System",
        "pronunciation": "hy-droh-nuh-froh-sis",
        "source": "NIDDK (NIH)",
        "en": {
            "meaning": "Swelling or stretching of the urine-collecting part of a kidney due to backed-up urine flow.",
            "purpose": "Imaging term indicating fluid fullness in the kidney collecting system."
        },
        "kn": {
            "meaning": "ಮೂತ್ರದ ಹರಿವಿನಲ್ಲಿ ಅಡಚಣೆಯಿಂದ ಮೂತ್ರಪಿಂಡದ ಒಳಭಾಗದಲ್ಲಿ ದ್ರವ ತುಂಬಿ ಊದಿಕೊಂಡಿರುವುದು.",
            "purpose": "ಮೂತ್ರಪಿಂಡದ ದ್ರವ ಸಂಗ್ರಹವನ್ನು ಸೂಚಿಸುವ ಸ್ಕ್ಯಾನ್ ಪದ."
        },
        "hi": {
            "meaning": "मूत्र प्रवाह में रुकावट के कारण गुर्दे के मूत्र संग्रहण भाग में सूजन या फैलाव।",
            "purpose": "गुर्दे में तरल भरने का वर्णन करने वाला इमेजिंग शब्द।"
        }
    },
    {
        "term": "Cardiomegaly",
        "aliases": ["Enlarged Heart"],
        "abbreviation": None,
        "full_form": "Cardiomegaly",
        "category": "Radiology & Imaging",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "kar-dee-oh-meg-uh-lee",
        "source": "NHLBI (NIH)",
        "en": {
            "meaning": "The heart shadow appears larger than expected on a chest X-ray or imaging study.",
            "purpose": "Imaging observation that clinicians correlate with blood pressure or echocardiography."
        },
        "kn": {
            "meaning": "ಎಕ್ಸ್-ರೇ ಅಥವಾ ಸ್ಕ್ಯಾನ್‌ನಲ್ಲಿ ಹೃದಯದ ಗಾತ್ರ ಸಾಮಾನ್ಯಕ್ಕಿಂತ ದೊಡ್ಡದಾಗಿ ಕಾಣಿಸುವುದು.",
            "purpose": "ಎದೆಯ ಎಕ್ಸ್-ರೇ ವರದಿಯಲ್ಲಿ ಹೃದಯದ ಗಾತ್ರವನ್ನು ವಿವರಿಸುವ ಪದ."
        },
        "hi": {
            "meaning": "एक्स-रे या इमेजिंग में हृदय का आकार सामान्य से बड़ा दिखाई देना।",
            "purpose": "इमेजिंग अवलोकन जिसे चिकित्सक अन्य हृदय जांचों से जोड़कर देखते हैं।"
        }
    },
    {
        "term": "Pleural Effusion",
        "aliases": ["Effusion"],
        "abbreviation": None,
        "full_form": "Pleural Effusion",
        "category": "Radiology & Imaging",
        "body_system": "Lungs & Respiratory System",
        "pronunciation": "ploor-ul ih-fyoo-zhun",
        "source": "NHLBI (NIH)",
        "en": {
            "meaning": "Extra fluid collected in the thin space between the lungs and the chest wall.",
            "purpose": "Radiology term describing fluid around the lung."
        },
        "kn": {
            "meaning": "ಶ್ವಾಸಕೋಶ ಮತ್ತು ಎದೆಯ ಗೋಡೆಯ ನಡುವಿನ ಜಾಗದಲ್ಲಿ ಹೆಚ್ಚುವರಿ ದ್ರವ ಸಂಗ್ರಹವಾಗಿರುವುದು.",
            "purpose": "ಶ್ವಾಸಕೋಶದ ಸುತ್ತಲಿನ ದ್ರವವನ್ನು ವಿವರಿಸುವ ಪದ."
        },
        "hi": {
            "meaning": "फेफड़ों और छाती की दीवार के बीच की पतली जगह में अतिरिक्त तरल जमा होना।",
            "purpose": "फेफड़ों के आसपास तरल का वर्णन करने वाला रेडियोलॉजी शब्द।"
        }
    },
    {
        "term": "Consolidation",
        "aliases": ["Pulmonary Consolidation", "Airspace Opacity"],
        "abbreviation": None,
        "full_form": "Pulmonary Consolidation",
        "category": "Radiology & Imaging",
        "body_system": "Lungs & Respiratory System",
        "pronunciation": "kun-sol-ih-day-shun",
        "source": "RadiologyInfo / RSNA",
        "en": {
            "meaning": "A region of lung tissue filled with fluid, mucus, or inflammatory cells instead of air.",
            "purpose": "Chest X-ray or CT finding often evaluated for infection or inflammation."
        },
        "kn": {
            "meaning": "ಶ್ವಾಸಕೋಶದ ಗಾಳಿಯ ಚೀಲಗಳಲ್ಲಿ ಗಾಳಿಯ ಬದಲು ದ್ರವ ಅಥವಾ ಕಫ ತುಂಬಿರುವ ಪ್ರದೇಶ.",
            "purpose": "ಎದೆಯ ಎಕ್ಸ್-ರೇ ಅಥವಾ ಸಿಟಿ ಸ್ಕ್ಯಾನ್‌ನಲ್ಲಿ ಕಂಡುಬರುವ ಬದಲಾವಣೆ."
        },
        "hi": {
            "meaning": "फेफड़े के ऊतकों का ऐसा क्षेत्र जो हवा के बजाय तरल या सूजन वाली कोशिकाओं से भर गया हो।",
            "purpose": "चेस्ट एक्स-रे या सीटी स्कैन में संक्रमण या सूजन के आकलन हेतु।"
        }
    },
    {
        "term": "Atelectasis",
        "aliases": ["Subsegmental Atelectasis"],
        "abbreviation": None,
        "full_form": "Atelectasis",
        "category": "Radiology & Imaging",
        "body_system": "Lungs & Respiratory System",
        "pronunciation": "at-uh-lek-tuh-sis",
        "source": "NHLBI (NIH)",
        "en": {
            "meaning": "Partial collapse or incomplete expansion of tiny air sacs in a small part of the lung.",
            "purpose": "Common chest imaging observation, sometimes simply from taking a shallow breath."
        },
        "kn": {
            "meaning": "ಶ್ವಾಸಕೋಶದ ಒಂದು ಸಣ್ಣ ಭಾಗದ ಗಾಳಿಯ ಚೀಲಗಳು ಪೂರ್ಣವಾಗಿ ಹಿಗ್ಗದಿರುವುದು.",
            "purpose": "ಎದೆಯ ಸ್ಕ್ಯಾನ್‌ನಲ್ಲಿ ಕಂಡುಬರುವ ಸಾಮಾನ್ಯ ವೀಕ್ಷಣೆ."
        },
        "hi": {
            "meaning": "फेफड़े के एक छोटे हिस्से की वायु थैलियों का आंशिक रूप से सिकुड़ना या कम फैलना।",
            "purpose": "चेस्ट इमेजिंग में दिखने वाला सामान्य अवलोकन।"
        }
    },
    {
        "term": "Disc Bulge",
        "aliases": ["Disc Protrusion", "Disc Herniation", "Intervertebral Disc Bulge"],
        "abbreviation": None,
        "full_form": "Intervertebral Disc Bulge / Protrusion",
        "category": "Radiology & Imaging",
        "body_system": "Skeletal System",
        "pronunciation": "disk bulj",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "The soft cushion (disc) between spine bones extends slightly outward beyond its normal border.",
            "purpose": "Spine MRI term describing disc shape; clinicians check whether it touches nearby nerves."
        },
        "kn": {
            "meaning": "ಬೆನ್ನುಮೂಳೆಗಳ ನಡುವಿನ ಮೃದುವಾದ ಡಿಸ್ಕ್ ಸ್ವಲ್ಪ ಹೊರಕ್ಕೆ ಚಾಚಿಕೊಂಡಿರುವುದು.",
            "purpose": "ಬೆನ್ನುಮೂಳೆಯ ಎಂಆರ್‌ಐ ವರದಿಯಲ್ಲಿ ಡಿಸ್ಕ್ ಸ್ಥಿತಿಯನ್ನು ವಿವರಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "रीढ़ की हड्डियों के बीच की नरम गद्दी (डिस्क) का अपनी सामान्य सीमा से थोड़ा बाहर उभरना।",
            "purpose": "स्पाइन एमआरआई में डिस्क के आकार का वर्णन करने वाला शब्द।"
        }
    },
    {
        "term": "Spinal Stenosis",
        "aliases": ["Canal Stenosis", "Neural Foraminal Narrowing"],
        "abbreviation": None,
        "full_form": "Spinal Canal Stenosis",
        "category": "Radiology & Imaging",
        "body_system": "Skeletal System",
        "pronunciation": "spy-nul stuh-noh-sis",
        "source": "NIAMS (NIH)",
        "en": {
            "meaning": "Narrowing of the spaces within the spine that hold the spinal cord or nerve roots.",
            "purpose": "MRI/CT term describing available space around spinal nerves."
        },
        "kn": {
            "meaning": "ಬೆನ್ನುಹುರಿ ಅಥವಾ ನರಗಳು ಹಾದುಹೋಗುವ ಬೆನ್ನುಮೂಳೆಯ ಒಳಗಿನ ಜಾಗವು ಕಿರಿದಾಗಿರುವುದು.",
            "purpose": "ಬೆನ್ನುಮೂಳೆಯ ಸ್ಕ್ಯಾನ್ ವರದಿಯಲ್ಲಿ ನರಗಳ ಜಾಗವನ್ನು ವಿವರಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "रीढ़ की हड्डी के भीतर उस स्थान का संकरा होना जिसमें रीढ़ की हड्डी या नसें होती हैं।",
            "purpose": "एमआरआई/सीटी में नसों के आसपास की जगह का वर्णन करने वाला शब्द।"
        }
    },
    {
        "term": "Unremarkable",
        "aliases": ["No Significant Abnormality", "Normal Study", "Within Normal Limits"],
        "abbreviation": "WNL",
        "full_form": "Unremarkable / Within Normal Limits",
        "category": "Radiology & Imaging",
        "body_system": "General",
        "pronunciation": "un-rih-mar-kuh-bul",
        "source": "RadiologyInfo / RSNA",
        "en": {
            "meaning": "In medical reports, 'unremarkable' is good news—it means nothing unusual or concerning was seen.",
            "purpose": "Indicates normal appearance of the examined structure."
        },
        "kn": {
            "meaning": "ವೈದ್ಯಕೀಯ ವರದಿಗಳಲ್ಲಿ 'ಅನ್‌ರಿಮಾರ್ಕಬಲ್' ಎಂದರೆ ಯಾವುದೇ ಅಸಹಜ ಅಥವಾ ಆತಂಕಕಾರಿ ಅಂಶ ಕಂಡುಬಂದಿಲ್ಲ ಎಂಬ ಒಳ್ಳೆಯ ಸುದ್ದಿ.",
            "purpose": "ಪರೀಕ್ಷಿಸಿದ ಅಂಗವು ಸಾಮಾನ್ಯವಾಗಿದೆ ಎಂದು ಸೂಚಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "चिकित्सा रिपोर्ट में 'अनरिमार्केबल' का अर्थ है कि कोई असामान्य या चिंताजनक बात नहीं दिखी (यह एक अच्छा संकेत है)।",
            "purpose": "जांचे गए अंग की सामान्य स्थिति को दर्शाता है।"
        }
    },
    {
        "term": "Benign",
        "aliases": ["Benign Appearing"],
        "abbreviation": None,
        "full_form": "Benign",
        "category": "Radiology & Imaging",
        "body_system": "General",
        "pronunciation": "bih-nyn",
        "source": "NCI (NIH)",
        "en": {
            "meaning": "Not cancerous; unlikely to spread or behave aggressively.",
            "purpose": "Reassuring descriptive term used in imaging or tissue reports."
        },
        "kn": {
            "meaning": "ಕ್ಯಾನ್ಸರ್ ಅಲ್ಲದ; ಹರಡುವ ಸ್ವಭಾವ ಹೊಂದಿರದ ಸಾಮಾನ್ಯ ಬೆಳವಣಿಗೆ.",
            "purpose": "ಸೌಮ್ಯವಾದ ಮತ್ತು ಅಪಾಯಕಾರಿಯಲ್ಲದ ಸ್ಥಿತಿಯನ್ನು ವಿವರಿಸಲು."
        },
        "hi": {
            "meaning": "कैंसर रहित; जिसके फैलने की संभावना नहीं होती।",
            "purpose": "इमेजिंग या ऊतक रिपोर्ट में प्रयुक्त आश्वस्त करने वाला शब्द।"
        }
    },
    {
        "term": "Lymphadenopathy",
        "aliases": ["Enlarged Lymph Nodes"],
        "abbreviation": None,
        "full_form": "Lymphadenopathy",
        "category": "Radiology & Imaging",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "lim-fad-uh-nop-uh-thee",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Swelling or enlargement of lymph nodes, which commonly react when the immune system fights infection.",
            "purpose": "Imaging description of lymph node size."
        },
        "kn": {
            "meaning": "ದುಗ್ಧರಸ ಗ್ರಂಥಿಗಳು (ಲಿಂಫ್ ನೋಡ್ಸ್) ಊದಿಕೊಂಡಿರುವುದು; ಸೋಂಕಿನ ವಿರುದ್ಧ ರೋಗನಿರೋಧಕ ವ್ಯವಸ್ಥೆ ಹೋರಾಡುವಾಗ ಇದು ಸಾಮಾನ್ಯವಾಗಿ ಕಾಣಿಸಿಕೊಳ್ಳುತ್ತದೆ.",
            "purpose": "ಲಿಂಫ್ ಗ್ರಂಥಿಗಳ ಗಾತ್ರವನ್ನು ವಿವರಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "लिम्फ नोड्स (लसीका ग्रंथियों) में सूजन या आकार बढ़ना, जो अक्सर संक्रमण से लड़ते समय होता है।",
            "purpose": "लिम्फ नोड के आकार का इमेजिंग विवरण।"
        }
    },
    {
        "term": "Oedema",
        "aliases": ["Edema", "Marrow Edema", "Soft Tissue Edema"],
        "abbreviation": None,
        "full_form": "Oedema / Edema",
        "category": "Radiology & Imaging",
        "body_system": "General",
        "pronunciation": "ih-dee-muh",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Swelling caused by excess fluid trapped in body tissues.",
            "purpose": "Describes localized tissue fluid on scans or physical exams."
        },
        "kn": {
            "meaning": "ದೇಹದ ಅಂಗಾಂಶಗಳಲ್ಲಿ ಹೆಚ್ಚುವರಿ ದ್ರವ ಸಂಗ್ರಹವಾಗುವುದರಿಂದ ಉಂಟಾಗುವ ಊತ.",
            "purpose": "ಅಂಗಾಂಶಗಳಲ್ಲಿನ ದ್ರವ ಸಂಗ್ರಹವನ್ನು ವಿವರಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "शरीर के ऊतकों में अतिरिक्त तरल जमा होने के कारण होने वाली सूजन।",
            "purpose": "स्कैन या जांच में ऊतक तरल का वर्णन करता है।"
        }
    },
    {
        "term": "Cyst",
        "aliases": ["Simple Cyst", "Cortical Cyst"],
        "abbreviation": None,
        "full_form": "Cyst",
        "category": "Radiology & Imaging",
        "body_system": "General",
        "pronunciation": "sist",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A small sac-like pocket in tissue that usually contains fluid or air; simple cysts are frequently harmless.",
            "purpose": "Describes a fluid-filled sac seen on ultrasound, CT, or MRI."
        },
        "kn": {
            "meaning": "ಅಂಗಾಂಶದಲ್ಲಿ ದ್ರವ ಅಥವಾ ಗಾಳಿಯನ್ನು ಹೊಂದಿರುವ ಸಣ್ಣ ಚೀಲ; ಸರಳ ಸಿಸ್ಟ್‌ಗಳು ಸಾಮಾನ್ಯವಾಗಿ ಹಾನಿಕಾರಕವಲ್ಲ.",
            "purpose": "ಸ್ಕ್ಯಾನ್‌ನಲ್ಲಿ ಕಂಡುಬರುವ ದ್ರವ ತುಂಬಿದ ಸಣ್ಣ ಚೀಲವನ್ನು ವಿವರಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "ऊतक में तरल या हवा से भरी एक छोटी थैली; साधारण सिस्ट अक्सर हानिरहित होते हैं।",
            "purpose": "स्कैन में दिखाई देने वाली तरल से भरी थैली का वर्णन करता है।"
        }
    },
    {
        "term": "Nodule",
        "aliases": ["Pulmonary Nodule", "Thyroid Nodule"],
        "abbreviation": None,
        "full_form": "Nodule",
        "category": "Radiology & Imaging",
        "body_system": "General",
        "pronunciation": "nod-yool",
        "source": "RadiologyInfo / RSNA",
        "en": {
            "meaning": "A small, rounded spot or lump of tissue seen on imaging; many nodules are benign and monitored over time.",
            "purpose": "Describes size and shape of a small localized tissue spot."
        },
        "kn": {
            "meaning": "ಸ್ಕ್ಯಾನ್‌ನಲ್ಲಿ ಕಂಡುಬರುವ ಸಣ್ಣ ದುಂಡಾದ ಗಂಟು ಅಥವಾ ಚುಕ್ಕೆ; ಅನೇಕ ಗಂಟುಗಳು ಹಾನಿಕಾರಕವಲ್ಲದಿರಬಹುದು.",
            "purpose": "ಚಿಕ್ಕ ಗಂಟಿನ ಗಾತ್ರ ಮತ್ತು ಆಕಾರವನ್ನು ವಿವರಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "इमेजिंग में दिखने वाला ऊतक का एक छोटा गोल धब्बा या गांठ; कई नोड्यूल हानिरहित होते हैं।",
            "purpose": "छोटे स्थानीय ऊतक धब्बे के आकार का वर्णन करता है।"
        }
    },
    {
        "term": "Calcification",
        "aliases": ["Calcific Focus", "Calcified"],
        "abbreviation": None,
        "full_form": "Calcification",
        "category": "Radiology & Imaging",
        "body_system": "General",
        "pronunciation": "kal-sih-fih-kay-shun",
        "source": "RadiologyInfo / RSNA",
        "en": {
            "meaning": "Tiny deposits of calcium in soft tissue, often representing healed or age-related changes.",
            "purpose": "Notes bright calcium spots visible on X-rays or CT scans."
        },
        "kn": {
            "meaning": "ಮೃದು ಅಂಗಾಂಶಗಳಲ್ಲಿ ಕ್ಯಾಲ್ಸಿಯಂ ಸಂಗ್ರಹವಾಗುವುದು; ಇದು ಅನೇಕ ಬಾರಿ ಹಳೆಯ ಗುಣಮುಖವಾದ ಗುರುತುಗಳಾಗಿರುತ್ತವೆ.",
            "purpose": "ಎಕ್ಸ್-ರೇ ಅಥವಾ ಸಿಟಿ ಸ್ಕ್ಯಾನ್‌ನಲ್ಲಿ ಕಂಡುಬರುವ ಕ್ಯಾಲ್ಸಿಯಂ ಚುಕ್ಕೆಗಳನ್ನು ವಿವರಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "कोमल ऊतकों में कैल्शियम के छोटे जमाव, जो अक्सर पुराने ठीक हुए निशान या उम्र से जुड़े बदलाव होते हैं।",
            "purpose": "एक्स-रे या सीटी में दिखने वाले कैल्शियम धब्बों का वर्णन करता है।"
        }
    },
    {
        "term": "Fracture",
        "aliases": ["Hairline Fracture", "Stress Fracture"],
        "abbreviation": None,
        "full_form": "Bone Fracture",
        "category": "Radiology & Imaging",
        "body_system": "Skeletal System",
        "pronunciation": "frak-cher",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A break or crack in the continuity of a bone.",
            "purpose": "Identifies whether bone integrity is intact or broken on imaging."
        },
        "kn": {
            "meaning": "ಮೂಳೆಯಲ್ಲಿ ಉಂಟಾದ ಬಿರುಕು ಅಥವಾ ಮುರಿತ.",
            "purpose": "ಎಕ್ಸ್-ರೇ ಅಥವಾ ಸ್ಕ್ಯಾನ್‌ನಲ್ಲಿ ಮೂಳೆಯ ಸ್ಥಿತಿಯನ್ನು ತಿಳಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "हड्डी की निरंतरता में दरार या टूटना।",
            "purpose": "इमेजिंग में हड्डी के टूटने की पुष्टि या अनुपस्थिति दर्शाता है।"
        }
    },
    {
        "term": "Ischaemia",
        "aliases": ["Ischemia", "Ischaemic Change", "Microvascular Ischemia"],
        "abbreviation": None,
        "full_form": "Ischaemia",
        "category": "Clinical Terminology",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "ih-skee-mee-uh",
        "source": "NHLBI (NIH)",
        "en": {
            "meaning": "Reduced blood flow and oxygen supply to a tissue or organ.",
            "purpose": "Describes restricted circulation noted on heart or brain evaluations."
        },
        "kn": {
            "meaning": "ಅಂಗಾಂಶ ಅಥವಾ ಅಂಗಕ್ಕೆ ರಕ್ತ ಮತ್ತು ಆಮ್ಲಜನಕದ ಹರಿವು ಕಡಿಮೆಯಾಗಿರುವುದು.",
            "purpose": "ರಕ್ತ ಸಂಚಾರದಲ್ಲಿನ ಕೊರತೆಯನ್ನು ವಿವರಿಸುವ ವೈದ್ಯಕೀಯ ಪದ."
        },
        "hi": {
            "meaning": "किसी ऊतक या अंग में रक्त प्रवाह और ऑक्सीजन की आपूर्ति कम होना।",
            "purpose": "कम रक्त संचार का वर्णन करने वाला शब्द।"
        }
    },
    {
        "term": "Impression",
        "aliases": ["Conclusion", "Radiologist Impression"],
        "abbreviation": None,
        "full_form": "Clinical Impression / Conclusion",
        "category": "Report Structure",
        "body_system": "General",
        "pronunciation": "im-presh-un",
        "source": "RadiologyInfo / RSNA",
        "en": {
            "meaning": "The summary section at the end of an imaging report where the radiologist highlights the key findings.",
            "purpose": "Provides the main takeaway message for the referring doctor."
        },
        "kn": {
            "meaning": "ಸ್ಕ್ಯಾನ್ ವರದಿಯ ಕೊನೆಯಲ್ಲಿ ರೇಡಿಯಾಲಜಿಸ್ಟ್ ನೀಡುವ ಮುಖ್ಯ ಸಾರಾಂಶ.",
            "purpose": "ವರದಿಯ ಪ್ರಮುಖ ತೀರ್ಮಾನವನ್ನು ತಿಳಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "इमेजिंग रिपोर्ट के अंत में सारांश अनुभाग जहां रेडियोलॉजिस्ट मुख्य निष्कर्षों पर प्रकाश डालते हैं।",
            "purpose": "चिकित्सक के लिए मुख्य निष्कर्ष प्रदान करता है।"
        }
    },
    {
        "term": "Hypertension",
        "aliases": ["High Blood Pressure", "HTN"],
        "abbreviation": "HTN",
        "full_form": "Hypertension",
        "category": "Clinical Terminology",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "hy-per-ten-shun",
        "source": "WHO / NHLBI",
        "en": {
            "meaning": "Persistently elevated blood pressure against the walls of the arteries.",
            "purpose": "Common clinical history term noted on discharge summaries and lab forms."
        },
        "kn": {
            "meaning": "ರಕ್ತನಾಳಗಳ ಗೋಡೆಗಳ ಮೇಲೆ ನಿರಂತರವಾಗಿ ಹೆಚ್ಚಿನ ರಕ್ತದೊತ್ತಡ ಇರುವುದು.",
            "purpose": "ಹೆಚ್ಚಿನ ರಕ್ತದೊತ್ತಡವನ್ನು ಸೂಚಿಸುವ ವೈದ್ಯಕೀಯ ಪದ."
        },
        "hi": {
            "meaning": "धमनियों की दीवारों पर रक्त का लगातार बढ़ा हुआ दबाव (उच्च रक्तचाप)।",
            "purpose": "डिस्चार्ज सारांश में प्रयुक्त सामान्य शब्द।"
        }
    },
    {
        "term": "Hypotension",
        "aliases": ["Low Blood Pressure"],
        "abbreviation": None,
        "full_form": "Hypotension",
        "category": "Clinical Terminology",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "hy-poh-ten-shun",
        "source": "NHLBI (NIH)",
        "en": {
            "meaning": "Blood pressure that is lower than the usual expected range.",
            "purpose": "Describes low blood pressure readings."
        },
        "kn": {
            "meaning": "ಸಾಮಾನ್ಯಕ್ಕಿಂತ ಕಡಿಮೆ ರಕ್ತದೊತ್ತಡ ಇರುವ ಸ್ಥಿತಿ.",
            "purpose": "ಕಡಿಮೆ ರಕ್ತದೊತ್ತಡವನ್ನು ಸೂಚಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "सामान्य अपेक्षा से कम रक्तचाप।",
            "purpose": "निम्न रक्तचाप को दर्शाता है।"
        }
    },
    {
        "term": "Tachycardia",
        "aliases": ["Fast Heart Rate"],
        "abbreviation": None,
        "full_form": "Tachycardia",
        "category": "Clinical Terminology",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "tak-ih-kar-dee-uh",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A resting heart rate faster than the usual adult range (typically above 100 beats per minute).",
            "purpose": "Describes elevated pulse or heart rhythm findings."
        },
        "kn": {
            "meaning": "ವಿಶ್ರಾಂತಿ ಸಮಯದಲ್ಲಿ ಹೃದಯ ಬಡಿತವು ಸಾಮಾನ್ಯಕ್ಕಿಂತ ವೇಗವಾಗಿರುವುದು (ನಿಮಿಷಕ್ಕೆ 100ಕ್ಕಿಂತ ಹೆಚ್ಚು).",
            "purpose": "ವೇಗದ ಹೃದಯ ಬಡಿತವನ್ನು ಸೂಚಿಸುವ ಪದ."
        },
        "hi": {
            "meaning": "आराम की स्थिति में हृदय गति सामान्य से तेज होना (आमतौर पर 100 बीट प्रति मिनट से अधिक)।",
            "purpose": "तेज हृदय गति का वर्णन करता है।"
        }
    },
    {
        "term": "Bradycardia",
        "aliases": ["Slow Heart Rate"],
        "abbreviation": None,
        "full_form": "Bradycardia",
        "category": "Clinical Terminology",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "bray-dee-kar-dee-uh",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A resting heart rate slower than the usual adult range (typically below 60 beats per minute).",
            "purpose": "Describes slower heart rhythm findings."
        },
        "kn": {
            "meaning": "ವಿಶ್ರಾಂತಿ ಸಮಯದಲ್ಲಿ ಹೃದಯ ಬಡಿತವು ಸಾಮಾನ್ಯಕ್ಕಿಂತ ನಿಧಾನವಾಗಿರುವುದು (ನಿಮಿಷಕ್ಕೆ 60ಕ್ಕಿಂತ ಕಡಿಮೆ).",
            "purpose": "ನಿಧಾನಗತಿಯ ಹೃದಯ ಬಡಿತವನ್ನು ಸೂಚಿಸುವ ಪದ."
        },
        "hi": {
            "meaning": "आराम की स्थिति में हृदय गति सामान्य से धीमी होना (आमतौर पर 60 बीट प्रति मिनट से कम)।",
            "purpose": "धीमी हृदय गति का वर्णन करता है।"
        }
    },
    {
        "term": "Pyrexia",
        "aliases": ["Febrile", "Fever"],
        "abbreviation": None,
        "full_form": "Pyrexia (Fever)",
        "category": "Clinical Terminology",
        "body_system": "General",
        "pronunciation": "py-rek-see-uh",
        "source": "NHS / MedlinePlus",
        "en": {
            "meaning": "Medical term for fever—a body temperature higher than normal.",
            "purpose": "Commonly seen in discharge summaries and clinical notes."
        },
        "kn": {
            "meaning": "ಜ್ವರಕ್ಕೆ ಬಳಸುವ ವೈದ್ಯಕೀಯ ಪದ (ದೇಹದ ಉಷ್ಣತೆ ಸಾಮಾನ್ಯಕ್ಕಿಂತ ಹೆಚ್ಚಿರುವುದು).",
            "purpose": "ವೈದ್ಯಕೀಯ ಟಿಪ್ಪಣಿಗಳಲ್ಲಿ ಜ್ವರವನ್ನು ಸೂಚಿಸಲು."
        },
        "hi": {
            "meaning": "बुखार के लिए चिकित्सा शब्द—शरीर का तापमान सामान्य से अधिक होना।",
            "purpose": "डिस्चार्ज सारांश में बुखार दर्शाने के लिए प्रयुक्त।"
        }
    },
    {
        "term": "Hypothyroidism",
        "aliases": ["Underactive Thyroid"],
        "abbreviation": None,
        "full_form": "Hypothyroidism",
        "category": "Thyroid Profile",
        "body_system": "Thyroid & Endocrine",
        "pronunciation": "hy-poh-thy-roy-diz-um",
        "source": "NIDDK (NIH)",
        "en": {
            "meaning": "A state where the thyroid gland makes less thyroid hormone than the body needs, often reflected by elevated TSH.",
            "purpose": "Helps explain thyroid hormone imbalance."
        },
        "kn": {
            "meaning": "ಥೈರಾಯ್ಡ್ ಗ್ರಂಥಿಯು ದೇಹಕ್ಕೆ ಬೇಕಾದಷ್ಟು ಹಾರ್ಮೋನ್ ಉತ್ಪಾದಿಸದಿರುವ ಸ್ಥಿತಿ.",
            "purpose": "ಥೈರಾಯ್ಡ್ ಕೊರತೆಯನ್ನು ವಿವರಿಸುವ ಪದ."
        },
        "hi": {
            "meaning": "ऐसी स्थिति जिसमें थायरॉयड ग्रंथि शरीर की आवश्यकता से कम हार्मोन बनाती है।",
            "purpose": "थायरॉयड हार्मोन की कमी को समझाता है।"
        }
    },
    {
        "term": "Hyperthyroidism",
        "aliases": ["Overactive Thyroid", "Thyrotoxicosis"],
        "abbreviation": None,
        "full_form": "Hyperthyroidism",
        "category": "Thyroid Profile",
        "body_system": "Thyroid & Endocrine",
        "pronunciation": "hy-per-thy-roy-diz-um",
        "source": "NIDDK (NIH)",
        "en": {
            "meaning": "A state where the thyroid gland produces too much thyroid hormone, speeding up metabolism.",
            "purpose": "Explains overactive thyroid test patterns."
        },
        "kn": {
            "meaning": "ಥೈರಾಯ್ಡ್ ಗ್ರಂಥಿಯು ಅಗತ್ಯಕ್ಕಿಂತ ಹೆಚ್ಚು ಹಾರ್ಮೋನ್ ಉತ್ಪಾದಿಸುವ ಸ್ಥಿತಿ.",
            "purpose": "ಅತಿಯಾದ ಥೈರಾಯ್ಡ್ ಚಟುವಟಿಕೆಯನ್ನು ವಿವರಿಸುವ ಪದ."
        },
        "hi": {
            "meaning": "ऐसी स्थिति जिसमें थायरॉयड ग्रंथि बहुत अधिक हार्मोन बनाती है।",
            "purpose": "अतिसक्रिय थायरॉयड पैटर्न को समझाता है।"
        }
    },
    {
        "term": "Urine Specific Gravity",
        "aliases": ["Specific Gravity", "Sp. Gravity"],
        "abbreviation": "SG",
        "full_form": "Urine Specific Gravity",
        "category": "Urine Examination",
        "body_system": "Kidneys & Urinary System",
        "pronunciation": "yoor-in spuh-sif-ik grav-ih-tee",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Measures how concentrated urine is compared with plain water.",
            "purpose": "Reflects hydration status and the kidneys' ability to concentrate urine."
        },
        "kn": {
            "meaning": "ಶುದ್ಧ ನೀರಿಗೆ ಹೋಲಿಸಿದರೆ ಮೂತ್ರವು ಎಷ್ಟು ಸಾಂದ್ರವಾಗಿದೆ ಎಂಬುದರ ಅಳತೆ.",
            "purpose": "ದೇಹದ ನೀರಿನ ಮಟ್ಟ ಮತ್ತು ಮೂತ್ರಪಿಂಡಗಳ ಕಾರ್ಯವನ್ನು ತಿಳಿಯಲು."
        },
        "hi": {
            "meaning": "यह मापता है कि सादे पानी की तुलना में मूत्र कितना गाढ़ा है।",
            "purpose": "जलयोजन और गुर्दे की मूत्र गाढ़ा करने की क्षमता दर्शाता है।"
        }
    },
    {
        "term": "Urine Albumin / Protein",
        "aliases": ["Urine Protein", "Proteinuria", "Microalbumin"],
        "abbreviation": "U-ALB",
        "full_form": "Urine Albumin / Protein",
        "category": "Urine Examination",
        "body_system": "Kidneys & Urinary System",
        "pronunciation": "yoor-in al-byoo-min",
        "source": "NIDDK (NIH)",
        "en": {
            "meaning": "Checks whether protein is leaking into the urine; healthy kidneys usually keep protein in the blood.",
            "purpose": "Screens for early kidney filtering stress."
        },
        "kn": {
            "meaning": "ಮೂತ್ರದಲ್ಲಿ ಪ್ರೋಟೀನ್ ಸೋರಿಕೆಯಾಗುತ್ತಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸುವ ಪರೀಕ್ಷೆ.",
            "purpose": "ಮೂತ್ರಪಿಂಡಗಳ ಶೋಧನೆಯ ಆರೋಗ್ಯವನ್ನು ಪರೀಕ್ಷಿಸಲು."
        },
        "hi": {
            "meaning": "जांचता है कि क्या मूत्र में प्रोटीन आ रहा है; स्वस्थ गुर्दे आमतौर पर प्रोटीन को रक्त में ही रखते हैं।",
            "purpose": "गुर्दे की शुरुआती जांच के लिए।"
        }
    },
    {
        "term": "Urine Pus Cells",
        "aliases": ["Pus Cells", "Leukocytes in Urine", "Pyuria"],
        "abbreviation": None,
        "full_form": "Urine Pus Cells (Leukocytes)",
        "category": "Urine Examination",
        "body_system": "Kidneys & Urinary System",
        "pronunciation": "pus sels",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "White blood cells seen in urine under a microscope; higher counts can occur with urinary tract irritation or infection.",
            "purpose": "Helps check for urinary tract inflammation or infection."
        },
        "kn": {
            "meaning": "ಮೂತ್ರದಲ್ಲಿ ಕಂಡುಬರುವ ಬಿಳಿ ರಕ್ತ ಕಣಗಳು; ಇವುಗಳ ಸಂಖ್ಯೆ ಹೆಚ್ಚಾದರೆ ಮೂತ್ರನಾಳದ ಸೋಂಕು ಇರಬಹುದು.",
            "purpose": "ಮೂತ್ರನಾಳದ ಸೋಂಕು ಅಥವಾ ಉರಿಯೂತವನ್ನು ಪರೀಕ್ಷಿಸಲು."
        },
        "hi": {
            "meaning": "माइक्रोस्कोप के नीचे मूत्र में दिखने वाली श्वेत रक्त कोशिकाएं; अधिक संख्या मूत्र पथ के संक्रमण में दिख सकती है।",
            "purpose": "मूत्र पथ की सूजन या संक्रमण की जांच के लिए।"
        }
    },
    {
        "term": "Glycosuria",
        "aliases": ["Urine Glucose", "Urine Sugar"],
        "abbreviation": None,
        "full_form": "Glycosuria (Glucose in Urine)",
        "category": "Urine Examination",
        "body_system": "Kidneys & Urinary System",
        "pronunciation": "gly-koh-syoor-ee-uh",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Presence of detectable sugar (glucose) in the urine.",
            "purpose": "Often checked alongside blood glucose tests."
        },
        "kn": {
            "meaning": "ಮೂತ್ರದಲ್ಲಿ ಸಕ್ಕರೆ (ಗ್ಲೂಕೋಸ್) ಅಂಶ ಕಂಡುಬರುವುದು.",
            "purpose": "ರಕ್ತದ ಸಕ್ಕರೆ ಪರೀಕ್ಷೆಯೊಂದಿಗೆ ಮೂತ್ರದಲ್ಲಿ ಸಕ್ಕರೆ ಪರೀಕ್ಷಿಸಲು."
        },
        "hi": {
            "meaning": "मूत्र में शर्करा (ग्लूकोज) की उपस्थिति।",
            "purpose": "अक्सर रक्त शर्करा जांच के साथ देखा जाता है।"
        }
    },
    {
        "term": "Haematuria",
        "aliases": ["Hematuria", "Urine RBC", "Blood in Urine"],
        "abbreviation": None,
        "full_form": "Haematuria",
        "category": "Urine Examination",
        "body_system": "Kidneys & Urinary System",
        "pronunciation": "hee-muh-tyoor-ee-uh",
        "source": "NIDDK (NIH)",
        "en": {
            "meaning": "Presence of red blood cells in the urine (microscopic or visible).",
            "purpose": "Urinalysis finding reviewed for kidney stones, infection, or irritation."
        },
        "kn": {
            "meaning": "ಮೂತ್ರದಲ್ಲಿ ಕೆಂಪು ರಕ್ತ ಕಣಗಳು ಕಂಡುಬರುವುದು.",
            "purpose": "ಮೂತ್ರಪಿಂಡದ ಕಲ್ಲುಗಳು ಅಥವಾ ಸೋಂಕನ್ನು ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "मूत्र में लाल रक्त कोशिकाओं की उपस्थिति।",
            "purpose": "गुर्दे की पथरी या संक्रमण के आकलन में मदद करता है।"
        }
    },
    {
        "term": "Ketones",
        "aliases": ["Urine Ketones", "Ketonuria"],
        "abbreviation": None,
        "full_form": "Urine Ketone Bodies",
        "category": "Urine Examination",
        "body_system": "Endocrine & Metabolic",
        "pronunciation": "kee-tohnz",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Substances produced when the body breaks down fat for energy instead of glucose.",
            "purpose": "Checked during fasting, low-carb states, or blood sugar evaluation."
        },
        "kn": {
            "meaning": "ಶಕ್ತಿಗಾಗಿ ದೇಹವು ಗ್ಲೂಕೋಸ್ ಬದಲು ಕೊಬ್ಬನ್ನು ಬಳಸಿದಾಗ ಉಂಟಾಗುವ ಪದಾರ್ಥಗಳು.",
            "purpose": "ಉಪವಾಸ ಅಥವಾ ರಕ್ತದ ಸಕ್ಕರೆ ಮೌಲ್ಯಮಾಪನದಲ್ಲಿ ಪರೀಕ್ಷಿಸಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "वे पदार्थ जो तब बनते हैं जब शरीर ऊर्जा के लिए ग्लूकोज के बजाय वसा को तोड़ता है।",
            "purpose": "उपवास या रक्त शर्करा मूल्यांकन में जांचा जाता है।"
        }
    },
    {
        "term": "Troponin",
        "aliases": ["Troponin I", "Troponin T", "hs-Troponin"],
        "abbreviation": "cTnI / cTnT",
        "full_form": "Cardiac Troponin",
        "category": "Cardiac Markers",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "troh-puh-nin",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A protein released into the blood when heart muscle cells experience injury or stress.",
            "purpose": "Urgent blood test used to evaluate chest symptoms and heart muscle strain."
        },
        "kn": {
            "meaning": "ಹೃದಯದ ಸ್ನಾಯುಗಳಿಗೆ ಒತ್ತಡ ಅಥವಾ ಹಾನಿಯಾದಾಗ ರಕ್ತಕ್ಕೆ ಬಿಡುಗಡೆಯಾಗುವ ಪ್ರೋಟೀನ್.",
            "purpose": "ಹೃದಯದ ಸ್ನಾಯುಗಳ ಆರೋಗ್ಯವನ್ನು ತುರ್ತಾಗಿ ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "हृदय की मांसपेशियों को तनाव या चोट लगने पर रक्त में छोड़ा जाने वाला प्रोटीन।",
            "purpose": "हृदय की मांसपेशियों की स्थिति का आकलन करने वाला महत्वपूर्ण परीक्षण।"
        }
    },
    {
        "term": "D-Dimer",
        "aliases": ["D Dimer"],
        "abbreviation": "D-Dimer",
        "full_form": "Fibrin Degradation Fragment D-Dimer",
        "category": "Cardiac Markers",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "dee-dy-mer",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A small protein fragment present in the blood after a blood clot breaks down.",
            "purpose": "Helps clinicians rule out abnormal blood clots when levels are normal."
        },
        "kn": {
            "meaning": "ರಕ್ತದ ಹೆಪ್ಪು ಕರಗಿದ ನಂತರ ರಕ್ತದಲ್ಲಿ ಉಳಿಯುವ ಸಣ್ಣ ಪ್ರೋಟೀನ್ ತುಣುಕು.",
            "purpose": "ರಕ್ತ ಹೆಪ್ಪುಗಟ್ಟುವಿಕೆ ಸಮಸ್ಯೆಗಳನ್ನು ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "रक्त का थक्का टूटने के बाद रक्त में मौजूद एक छोटा प्रोटीन टुकड़ा।",
            "purpose": "सामान्य स्तर होने पर असामान्य रक्त के थक्कों की संभावना कम करने में मदद करता है।"
        }
    },
    {
        "term": "Serum Iron",
        "aliases": ["Iron", "Fe"],
        "abbreviation": "Fe",
        "full_form": "Serum Iron",
        "category": "Vitamins & Minerals",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "seer-um eye-ern",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "The amount of iron circulating in the liquid part of the blood.",
            "purpose": "Evaluated with ferritin and TIBC to investigate anaemia or iron overload."
        },
        "kn": {
            "meaning": "ರಕ್ತದ ದ್ರವ ಭಾಗದಲ್ಲಿ ಸಂಚರಿಸುತ್ತಿರುವ ಕಬ್ಬಿಣಾಂಶದ ಪ್ರಮಾಣ.",
            "purpose": "ಕಬ್ಬಿಣಾಂಶದ ಕೊರತೆ ಅಥವಾ ಹೆಚ್ಚಳವನ್ನು ಪರೀಕ್ಷಿಸಲು."
        },
        "hi": {
            "meaning": "रक्त के तरल भाग में घूम रहे आयरन की मात्रा।",
            "purpose": "एनीमिया या आयरन की स्थिति की जांच करने के लिए।"
        }
    },
    {
        "term": "TIBC",
        "aliases": ["Total Iron Binding Capacity"],
        "abbreviation": "TIBC",
        "full_form": "Total Iron-Binding Capacity",
        "category": "Vitamins & Minerals",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "tee-eye-bee-see",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Measures how well blood proteins (transferrin) can carry iron in the blood.",
            "purpose": "Helps clarify iron deficiency versus other causes of low haemoglobin."
        },
        "kn": {
            "meaning": "ರಕ್ತದ ಪ್ರೋಟೀನ್‌ಗಳು ಕಬ್ಬಿಣಾಂಶವನ್ನು ಸಾಗಿಸುವ ಸಾಮರ್ಥ್ಯವನ್ನು ಅಳೆಯುತ್ತದೆ.",
            "purpose": "ಕಬ್ಬಿಣಾಂಶದ ಕೊರತೆಯ ಕಾರಣವನ್ನು ಸ್ಪಷ್ಟಪಡಿಸಲು."
        },
        "hi": {
            "meaning": "मापता है कि रक्त प्रोटीन आयरन को कितनी अच्छी तरह ले जा सकते हैं।",
            "purpose": "आयरन की कमी के कारण को स्पष्ट करने में मदद करता है।"
        }
    },
    {
        "term": "Folate",
        "aliases": ["Folic Acid", "Vitamin B9"],
        "abbreviation": "FOL",
        "full_form": "Folate (Vitamin B9)",
        "category": "Vitamins & Minerals",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "foh-layt",
        "source": "ODS (NIH)",
        "en": {
            "meaning": "A B vitamin essential for making red blood cells and new DNA.",
            "purpose": "Checked alongside Vitamin B12 when evaluating large red blood cells (high MCV)."
        },
        "kn": {
            "meaning": "ಕೆಂಪು ರಕ್ತ ಕಣಗಳು ಮತ್ತು ಹೊಸ ಡಿಎನ್‌ಎ ನಿರ್ಮಾಣಕ್ಕೆ ಅಗತ್ಯವಾದ ಬಿ ವಿಟಮಿನ್.",
            "purpose": "ಬಿ12 ಜೊತೆಗೆ ರಕ್ತಹೀನತೆಯ ಕಾರಣವನ್ನು ತಿಳಿಯಲು."
        },
        "hi": {
            "meaning": "लाल रक्त कोशिकाओं और नए डीएनए बनाने के लिए आवश्यक विटामिन बी।",
            "purpose": "उच्च MCV या एनीमिया की जांच में बी12 के साथ देखा जाता है।"
        }
    },
    {
        "term": "Magnesium",
        "aliases": ["Serum Magnesium", "Mg"],
        "abbreviation": "Mg",
        "full_form": "Serum Magnesium",
        "category": "Electrolytes",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "mag-nee-zee-um",
        "source": "ODS (NIH)",
        "en": {
            "meaning": "A mineral needed for muscle relaxation, nerve signals, blood pressure, and steady heart rhythm.",
            "purpose": "Checks electrolyte balance."
        },
        "kn": {
            "meaning": "ಸ್ನಾಯು, ನರಗಳು ಮತ್ತು ಹೃದಯದ ಸ್ಥಿರ ಬಡಿತಕ್ಕೆ ಅಗತ್ಯವಾದ ಖನಿಜ.",
            "purpose": "ಖನಿಜ ಮತ್ತು ಎಲೆಕ್ಟ್ರೋಲೈಟ್ ಸಮತೋಲನವನ್ನು ಪರೀಕ್ಷಿಸಲು."
        },
        "hi": {
            "meaning": "मांसपेशियों, तंत्रिकाओं और स्थिर हृदय गति के लिए आवश्यक खनिज।",
            "purpose": "इलेक्ट्रोलाइट संतुलन की जांच करता है।"
        }
    },
    {
        "term": "Phosphorus",
        "aliases": ["Phosphate", "Serum Phosphorus"],
        "abbreviation": "PO4",
        "full_form": "Serum Phosphorus / Phosphate",
        "category": "Electrolytes",
        "body_system": "Skeletal System",
        "pronunciation": "fos-fuh-rus",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A mineral that works closely with calcium to build bones and store cellular energy.",
            "purpose": "Evaluates bone metabolism and kidney mineral handling."
        },
        "kn": {
            "meaning": "ಮೂಳೆಗಳನ್ನು ಬಲಪಡಿಸಲು ಕ್ಯಾಲ್ಸಿಯಂ ಜೊತೆ ಕೆಲಸ ಮಾಡುವ ಖನಿಜ.",
            "purpose": "ಮೂಳೆ ಮತ್ತು ಮೂತ್ರಪಿಂಡದ ಖನಿಜ ಸಮತೋಲನವನ್ನು ಅಳೆಯಲು."
        },
        "hi": {
            "meaning": "एक खनिज जो हड्डियों के निर्माण और ऊर्जा भंडारण के लिए कैल्शियम के साथ काम करता है।",
            "purpose": "हड्डी और गुर्दे के खनिज संतुलन का मूल्यांकन करता है।"
        }
    },
    {
        "term": "Bicarbonate",
        "aliases": ["HCO3", "Total CO2"],
        "abbreviation": "HCO3",
        "full_form": "Serum Bicarbonate",
        "category": "Electrolytes",
        "body_system": "Lungs & Respiratory System",
        "pronunciation": "by-kar-buh-nayt",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "An electrolyte that acts as a buffer to keep the blood's acid-base (pH) balance steady.",
            "purpose": "Assesses acid-base status alongside kidney and lung function."
        },
        "kn": {
            "meaning": "ರಕ್ತದ ಆಮ್ಲ-ಕ್ಷಾರ (pH) ಸಮತೋಲನವನ್ನು ಸ್ಥಿರವಾಗಿಡಲು ಸಹಾಯ ಮಾಡುವ ಎಲೆಕ್ಟ್ರೋಲೈಟ್.",
            "purpose": "ದೇಹದ pH ಸಮತೋಲನವನ್ನು ಪರೀಕ್ಷಿಸಲು."
        },
        "hi": {
            "meaning": "एक इलेक्ट्रोलाइट जो रक्त के अम्ल-क्षार (pH) संतुलन को स्थिर रखता है।",
            "purpose": "गुर्दे और फेफड़ों के कार्य के साथ अम्ल-क्षार स्थिति का आकलन करता है।"
        }
    },
    {
        "term": "Reticulocyte Count",
        "aliases": ["Reticulocytes", "Retic"],
        "abbreviation": "RETIC",
        "full_form": "Reticulocyte Count",
        "category": "Complete Blood Count",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "reh-tik-yoo-loh-syte",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Measures young, newly released red blood cells made by the bone marrow.",
            "purpose": "Shows how actively the bone marrow is producing new red blood cells."
        },
        "kn": {
            "meaning": "ಮೂಳೆ ಮಜ್ಜೆಯಿಂದ ಹೊಸದಾಗಿ ಬಿಡುಗಡೆಯಾದ ಎಳೆಯ ಕೆಂಪು ರಕ್ತ ಕಣಗಳ ಸಂಖ್ಯೆ.",
            "purpose": "ಮೂಳೆ ಮಜ್ಜೆಯ ರಕ್ತ ಉತ್ಪಾದನಾ ವೇಗವನ್ನು ತಿಳಿಯಲು."
        },
        "hi": {
            "meaning": "अस्थि मज्जा द्वारा बनाई गई नई और युवा लाल रक्त कोशिकाओं की संख्या को मापता है।",
            "purpose": "यह दर्शाता है कि अस्थि मज्जा कितनी सक्रियता से नई रक्त कोशिकाएं बना रही है।"
        }
    },
    {
        "term": "Prothrombin Time",
        "aliases": ["PT", "INR", "PT/INR"],
        "abbreviation": "PT / INR",
        "full_form": "Prothrombin Time / International Normalized Ratio",
        "category": "Coagulation",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "proh-throm-bin tym",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Measures how many seconds it takes for a blood clot to form.",
            "purpose": "Evaluates blood clotting pathways and monitors blood-thinning therapy."
        },
        "kn": {
            "meaning": "ರಕ್ತ ಹೆಪ್ಪುಗಟ್ಟಲು ಎಷ್ಟು ಸೆಕೆಂಡುಗಳು ಬೇಕಾಗುತ್ತವೆ ಎಂಬುದನ್ನು ಅಳೆಯುತ್ತದೆ.",
            "purpose": "ರಕ್ತ ಹೆಪ್ಪುಗಟ್ಟುವಿಕೆ ಮತ್ತು ಯಕೃತ್ತಿನ ಪ್ರೋಟೀನ್ ಕಾರ್ಯವನ್ನು ಪರೀಕ್ಷಿಸಲು."
        },
        "hi": {
            "meaning": "मापता है कि रक्त का थक्का जमने में कितने सेकंड लगते हैं।",
            "purpose": "रक्त के थक्के जमने की प्रक्रिया और दवा की निगरानी के लिए।"
        }
    },
    {
        "term": "aPTT",
        "aliases": ["APTT", "Activated Partial Thromboplastin Time"],
        "abbreviation": "aPTT",
        "full_form": "Activated Partial Thromboplastin Time",
        "category": "Coagulation",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "ay-pee-tee-tee",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Measures another part of the blood clotting cascade to check how quickly clots form.",
            "purpose": "Screens for bleeding or clotting factor variations."
        },
        "kn": {
            "meaning": "ರಕ್ತ ಹೆಪ್ಪುಗಟ್ಟುವ ಪ್ರಕ್ರಿಯೆಯ ವೇಗವನ್ನು ಅಳೆಯುವ ಮತ್ತೊಂದು ಪರೀಕ್ಷೆ.",
            "purpose": "ರಕ್ತಸ್ರಾವ ಅಥವಾ ಹೆಪ್ಪುಗಟ್ಟುವ ಅಂಶಗಳನ್ನು ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "रक्त के थक्के जमने की प्रक्रिया के एक अन्य मार्ग की गति को मापता है।",
            "purpose": "रक्तस्राव या थक्के के कारकों की जांच के लिए।"
        }
    },
    {
        "term": "Amylase",
        "aliases": ["Serum Amylase"],
        "abbreviation": "AMY",
        "full_form": "Serum Amylase",
        "category": "Digestive Enzymes",
        "body_system": "Liver & Digestive System",
        "pronunciation": "am-ih-layz",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A digestive enzyme mainly produced by the pancreas and salivary glands to break down carbohydrates.",
            "purpose": "Checked when evaluating abdominal pain or pancreatic inflammation."
        },
        "kn": {
            "meaning": "ಕಾರ್ಬೋಹೈಡ್ರೇಟ್‌ಗಳನ್ನು ಜೀರ್ಣಿಸಲು ಮೇದೋಜ್ಜೀರಕ ಗ್ರಂಥಿ ಮತ್ತು ಲಾಲಾರಸ ಗ್ರಂಥಿಗಳು ಉತ್ಪಾದಿಸುವ ಕಿಣ್ವ.",
            "purpose": "ಹೊಟ್ಟೆ ನೋವು ಅಥವಾ ಮೇದೋಜ್ಜೀರಕ ಗ್ರಂಥಿಯ ಸ್ಥಿತಿಯನ್ನು ಪರೀಕ್ಷಿಸಲು."
        },
        "hi": {
            "meaning": "कार्बोहाइड्रेट को पचाने के लिए अग्न्याशय और लार ग्रंथियों द्वारा बनाया जाने वाला पाचन एंजाइम।",
            "purpose": "पेट दर्द या अग्न्याशय की जांच के लिए।"
        }
    },
    {
        "term": "Lipase",
        "aliases": ["Serum Lipase"],
        "abbreviation": "LIP",
        "full_form": "Serum Lipase",
        "category": "Digestive Enzymes",
        "body_system": "Liver & Digestive System",
        "pronunciation": "ly-payz",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A digestive enzyme primarily from the pancreas that helps the body break down dietary fats.",
            "purpose": "Used to evaluate pancreatic health."
        },
        "kn": {
            "meaning": "ಆಹಾರದಲ್ಲಿನ ಕೊಬ್ಬನ್ನು ಜೀರ್ಣಿಸಲು ಮೇದೋಜ್ಜೀರಕ ಗ್ರಂಥಿಯಿಂದ ಉತ್ಪತ್ತಿಯಾಗುವ ಕಿಣ್ವ.",
            "purpose": "ಮೇದೋಜ್ಜೀರಕ ಗ್ರಂಥಿಯ ಆರೋಗ್ಯವನ್ನು ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "मुख्य रूप से अग्न्याशय से निकलने वाला पाचन एंजाइम जो वसा को पचाने में मदद करता है।",
            "purpose": "अग्न्याशय के स्वास्थ्य का आकलन करने के लिए।"
        }
    },
    {
        "term": "Lactate Dehydrogenase",
        "aliases": ["LDH"],
        "abbreviation": "LDH",
        "full_form": "Lactate Dehydrogenase",
        "category": "General Chemistry",
        "body_system": "General",
        "pronunciation": "el-dee-aych",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "An enzyme present in almost all body tissues that helps cells produce energy.",
            "purpose": "A general marker of cell turnover or tissue stress."
        },
        "kn": {
            "meaning": "ದೇಹದ ಬಹುತೇಕ ಎಲ್ಲಾ ಅಂಗಾಂಶಗಳಲ್ಲಿ ಕಂಡುಬರುವ ಶಕ್ತಿ ಉತ್ಪಾದನೆಯ ಕಿಣ್ವ.",
            "purpose": "ಅಂಗಾಂಶಗಳ ಒತ್ತಡದ ಸಾಮಾನ್ಯ ಸೂಚಕ."
        },
        "hi": {
            "meaning": "लगभग सभी शारीरिक ऊतकों में मौजूद एक एंजाइम जो कोशिकाओं को ऊर्जा बनाने में मदद करता है।",
            "purpose": "ऊतक तनाव या कोशिका नवीनीकरण का सामान्य संकेतक।"
        }
    },
    {
        "term": "Creatine Kinase",
        "aliases": ["CK", "CPK", "Creatine Phosphokinase"],
        "abbreviation": "CK / CPK",
        "full_form": "Creatine Kinase",
        "category": "Muscle & Cardiac",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "kree-uh-teen ky-nayz",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "An enzyme found in skeletal muscles, heart muscle, and the brain.",
            "purpose": "Evaluates muscle strain, intense exercise effects, or muscle inflammation."
        },
        "kn": {
            "meaning": "ಸ್ನಾಯುಗಳು, ಹೃದಯದ ಸ್ನಾಯು ಮತ್ತು ಮೆದುಳಿನಲ್ಲಿರುವ ಕಿಣ್ವ.",
            "purpose": "ಸ್ನಾಯುಗಳ ಒತ್ತಡ ಅಥವಾ ಉರಿಯೂತವನ್ನು ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "मांसपेशियों, हृदय की मांसपेशी और मस्तिष्क में पाया जाने वाला एंजाइम।",
            "purpose": "मांसपेशियों में तनाव या सूजन का मूल्यांकन करने के लिए।"
        }
    },
    {
        "term": "BNP / NT-proBNP",
        "aliases": ["BNP", "NT-proBNP", "B-Type Natriuretic Peptide"],
        "abbreviation": "BNP",
        "full_form": "B-Type Natriuretic Peptide",
        "category": "Cardiac Markers",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "bee-en-pee",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A hormone released by the heart chambers when they stretch or work harder than usual.",
            "purpose": "Helps evaluate shortness of breath and heart pumping workload."
        },
        "kn": {
            "meaning": "ಹೃದಯದ ಕೋಣೆಗಳು ಹೆಚ್ಚುವರಿ ಒತ್ತಡದಿಂದ ಕೆಲಸ ಮಾಡುವಾಗ ಬಿಡುಗಡೆಯಾಗುವ ಹಾರ್ಮೋನ್.",
            "purpose": "ಹೃದಯದ ಪಂಪಿಂಗ್ ಒತ್ತಡವನ್ನು ಅಳೆಯಲು."
        },
        "hi": {
            "meaning": "हृदय के कक्षों पर सामान्य से अधिक दबाव पड़ने पर छोड़ा जाने वाला हार्मोन।",
            "purpose": "हृदय के पंपिंग कार्यभार का आकलन करने के लिए।"
        }
    },
    {
        "term": "A/G Ratio",
        "aliases": ["Albumin Globulin Ratio", "Albumin/Globulin Ratio"],
        "abbreviation": "A/G",
        "full_form": "Albumin to Globulin Ratio",
        "category": "Liver Function",
        "body_system": "Liver & Digestive System",
        "pronunciation": "ay-jee ray-shee-oh",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Compares the amount of albumin protein to globulin protein in the blood.",
            "purpose": "Part of liver and protein balance panels."
        },
        "kn": {
            "meaning": "ರಕ್ತದಲ್ಲಿರುವ ಅಲ್ಬುಮಿನ್ ಮತ್ತು ಗ್ಲೋಬ್ಯುಲಿನ್ ಪ್ರೋಟೀನ್‌ಗಳ ನಡುವಿನ ಅನುಪಾತ.",
            "purpose": "ಯಕೃತ್ತು ಮತ್ತು ಪ್ರೋಟೀನ್ ಸಮತೋಲನವನ್ನು ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "रक्त में एल्ब्यूमिन और ग्लोब्युलिन प्रोटीन की मात्रा का अनुपात।",
            "purpose": "लिवर और प्रोटीन संतुलन पैनल का हिस्सा।"
        }
    },
    {
        "term": "Polycythaemia",
        "aliases": ["Polycythemia"],
        "abbreviation": None,
        "full_form": "Polycythaemia",
        "category": "Clinical Terminology",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "pol-ee-sy-thee-mee-uh",
        "source": "NHLBI (NIH)",
        "en": {
            "meaning": "A higher-than-expected concentration of red blood cells or haemoglobin in the blood.",
            "purpose": "Descriptive blood term reviewed alongside hydration and oxygen levels."
        },
        "kn": {
            "meaning": "ರಕ್ತದಲ್ಲಿ ಕೆಂಪು ರಕ್ತ ಕಣಗಳು ಅಥವಾ ಹಿಮೋಗ್ಲೋಬಿನ್ ಸಾಮಾನ್ಯಕ್ಕಿಂತ ಹೆಚ್ಚಾಗಿರುವ ಸ್ಥಿತಿ.",
            "purpose": "ಹೆಚ್ಚಿನ ಕೆಂಪು ರಕ್ತ ಕಣಗಳ ಮಟ್ಟವನ್ನು ವಿವರಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "रक्त में लाल रक्त कोशिकाओं या हीमोग्लोबिन की अपेक्षा से अधिक सांद्रता।",
            "purpose": "बढ़ी हुई लाल रक्त कोशिकाओं का वर्णन करने वाला शब्द।"
        }
    },
    {
        "term": "Thrombocytosis",
        "aliases": ["Elevated Platelets"],
        "abbreviation": None,
        "full_form": "Thrombocytosis",
        "category": "Clinical Terminology",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "throm-boh-sy-toh-sis",
        "source": "NHLBI (NIH)",
        "en": {
            "meaning": "A platelet count higher than the typical reference range.",
            "purpose": "Often reactive to inflammation, iron deficiency, or recovery from illness."
        },
        "kn": {
            "meaning": "ರಕ್ತದಲ್ಲಿ ಪ್ಲೇಟ್‌ಲೆಟ್‌ಗಳ ಸಂಖ್ಯೆ ಸಾಮಾನ್ಯಕ್ಕಿಂತ ಹೆಚ್ಚಾಗಿರುವ ಸ್ಥಿತಿ.",
            "purpose": "ಹೆಚ್ಚಿನ ಪ್ಲೇಟ್‌ಲೆಟ್ ಮಟ್ಟವನ್ನು ವಿವರಿಸುವ ಪದ."
        },
        "hi": {
            "meaning": "रक्त में प्लेटलेट्स की संख्या सामान्य संदर्भ सीमा से अधिक होना।",
            "purpose": "उच्च प्लेटलेट गणना का वर्णन करने वाला शब्द।"
        }
    },
    {
        "term": "Normocytic Normochromic",
        "aliases": ["Normocytic"],
        "abbreviation": None,
        "full_form": "Normocytic Normochromic Red Cells",
        "category": "Complete Blood Count",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "nor-moh-sit-ik",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Red blood cells appear normal in size (normocytic) and normal in haemoglobin colour/content (normochromic).",
            "purpose": "Common peripheral blood smear description."
        },
        "kn": {
            "meaning": "ಕೆಂಪು ರಕ್ತ ಕಣಗಳು ಸಾಮಾನ್ಯ ಗಾತ್ರ ಮತ್ತು ಸಾಮಾನ್ಯ ಹಿಮೋಗ್ಲೋಬಿನ್ ಬಣ್ಣವನ್ನು ಹೊಂದಿವೆ.",
            "purpose": "ರಕ್ತದ ಸ್ಮೀಯರ್ ಪರೀಕ್ಷೆಯಲ್ಲಿ ಕಣಗಳ ಸಾಮಾನ್ಯ ನೋಟವನ್ನು ವಿವರಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "लाल रक्त कोशिकाएं आकार (नॉर्मोसाइटिक) और हीमोग्लोबिन सामग्री (नॉर्मोक्रोमिक) में सामान्य दिखाई देती हैं।",
            "purpose": "ब्लड स्मीयर परीक्षण में सामान्य कोशिका विवरण।"
        }
    },
    {
        "term": "Microcytic Hypochromic",
        "aliases": ["Microcytic", "Hypochromic"],
        "abbreviation": None,
        "full_form": "Microcytic Hypochromic Red Cells",
        "category": "Complete Blood Count",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "my-kroh-sit-ik",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Red blood cells appear smaller than usual (microcytic) and paler due to less haemoglobin (hypochromic).",
            "purpose": "Peripheral smear pattern commonly evaluated for iron stores or thalassaemia trait."
        },
        "kn": {
            "meaning": "ಕೆಂಪು ರಕ್ತ ಕಣಗಳು ಸಾಮಾನ್ಯಕ್ಕಿಂತ ಚಿಕ್ಕದಾಗಿದ್ದು ಕಡಿಮೆ ಹಿಮೋಗ್ಲೋಬಿನ್ ಹೊಂದಿವೆ.",
            "purpose": "ಕಬ್ಬಿಣಾಂಶದ ಕೊರತೆ ಅಥವಾ ಇತರ ರಕ್ತಹೀನತೆಗಳನ್ನು ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "लाल रक्त कोशिकाएं सामान्य से छोटी और कम हीमोग्लोबिन के कारण हल्के रंग की दिखाई देती हैं।",
            "purpose": "आयरन की कमी या थैलेसीमिया जांच के लिए ब्लड स्मीयर पैटर्न।"
        }
    },
    {
        "term": "Normal Sinus Rhythm",
        "aliases": ["Sinus Rhythm", "NSR"],
        "abbreviation": "NSR",
        "full_form": "Normal Sinus Rhythm",
        "category": "Cardiac Markers",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "nor-mul sy-nus rith-um",
        "source": "AHA / MedlinePlus",
        "en": {
            "meaning": "The heart's electrical pacemaker is firing in a steady, healthy, normal pattern.",
            "purpose": "Reassuring ECG finding indicating regular heartbeat origin."
        },
        "kn": {
            "meaning": "ಹೃದಯದ ವಿದ್ಯುತ್ ಸಂಕೇತಗಳು ಸ್ಥಿರ ಮತ್ತು ಆರೋಗ್ಯಕರ ಲಯದಲ್ಲಿ ಬಡಿಯುತ್ತಿವೆ.",
            "purpose": "ಇಸಿಜಿ ಪರೀಕ್ಷೆಯಲ್ಲಿ ಸಾಮಾನ್ಯ ಹೃದಯ ಬಡಿತವನ್ನು ಸೂಚಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "हृदय का विद्युत पेसमेकर एक स्थिर और सामान्य पैटर्न में काम कर रहा है।",
            "purpose": "ईसीजी में नियमित और सामान्य हृदय लय को दर्शाता है।"
        }
    },
    {
        "term": "Parenchyma",
        "aliases": ["Renal Parenchyma", "Hepatic Parenchyma"],
        "abbreviation": None,
        "full_form": "Organ Parenchyma",
        "category": "Radiology & Imaging",
        "body_system": "General",
        "pronunciation": "puh-reng-kih-muh",
        "source": "RadiologyInfo / RSNA",
        "en": {
            "meaning": "The main functional tissue of an organ (such as the liver, kidney, lung, or brain).",
            "purpose": "Used in scan reports to describe whether organ tissue texture looks normal."
        },
        "kn": {
            "meaning": "ಯಕೃತ್ತು, ಮೂತ್ರಪಿಂಡ ಅಥವಾ ಮೆದುಳಿನಂತಹ ಅಂಗದ ಮುಖ್ಯ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಅಂಗಾಂಶ.",
            "purpose": "ಸ್ಕ್ಯಾನ್ ವರದಿಯಲ್ಲಿ ಅಂಗದ ಒಳಗಿನ ರಚನೆಯನ್ನು ವಿವರಿಸಲು."
        },
        "hi": {
            "meaning": "किसी अंग (जैसे लिवर, गुर्दा, फेफड़ा या मस्तिष्क) का मुख्य कार्यात्मक ऊतक।",
            "purpose": "स्कैन रिपोर्ट में अंग की बनावट का वर्णन करने के लिए।"
        }
    },
    {
        "term": "Echogenicity",
        "aliases": ["Hyperechoic", "Hypoechoic", "Anechoic", "Increased Echogenicity"],
        "abbreviation": None,
        "full_form": "Ultrasound Echogenicity",
        "category": "Radiology & Imaging",
        "body_system": "General",
        "pronunciation": "ek-oh-juh-nis-ih-tee",
        "source": "RadiologyInfo / RSNA",
        "en": {
            "meaning": "How brightly tissue reflects sound waves on an ultrasound image (bright = hyperechoic, dark = hypoechoic/anechoic).",
            "purpose": "Describes tissue appearance on ultrasound scans."
        },
        "kn": {
            "meaning": "ಅಲ್ಟ್ರಾಸೌಂಡ್ ಸ್ಕ್ಯಾನ್‌ನಲ್ಲಿ ಅಂಗಾಂಶವು ಶಬ್ದ ತರಂಗಗಳನ್ನು ಎಷ್ಟು ಪ್ರಕಾಶಮಾನವಾಗಿ ಪ್ರತಿಫಲಿಸುತ್ತದೆ ಎಂಬುದು.",
            "purpose": "ಅಲ್ಟ್ರಾಸೌಂಡ್ ಚಿತ್ರದ ನೋಟವನ್ನು ವಿವರಿಸುವ ತಾಂತ್ರಿಕ ಪದ."
        },
        "hi": {
            "meaning": "अल्ट्रासाउंड छवि पर ऊतक ध्वनि तरंगों को कितनी चमक के साथ दर्शाता है।",
            "purpose": "अल्ट्रासाउंड स्कैन में ऊतक के स्वरूप का वर्णन करता है।"
        }
    },
    {
        "term": "Ventricles (Brain)",
        "aliases": ["Cerebral Ventricles", "Ventricular System"],
        "abbreviation": None,
        "full_form": "Cerebral Ventricles",
        "category": "Radiology & Imaging",
        "body_system": "Brain & Nervous System",
        "pronunciation": "ven-trih-kuls",
        "source": "NINDS (NIH)",
        "en": {
            "meaning": "Fluid-filled cavities deep inside the brain that cushion and circulate cerebrospinal fluid.",
            "purpose": "Checked on brain CT/MRI to ensure normal fluid space size and symmetry."
        },
        "kn": {
            "meaning": "ಮೆದುಳಿನ ಒಳಗಿರುವ ದ್ರವ ತುಂಬಿದ ಕುಳಿಗಳು.",
            "purpose": "ಮೆದುಳಿನ ಸಿಟಿ ಅಥವಾ ಎಂಆರ್‌ಐ ವರದಿಯಲ್ಲಿ ದ್ರವದ ಜಾಗವನ್ನು ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "मस्तिष्क के भीतर तरल से भरी गुहाएं जो मस्तिष्क द्रव को प्रवाहित करती हैं।",
            "purpose": "ब्रेन सीटी/एमआरआई में सामान्य द्रव स्थान की जांच के लिए।"
        }
    },
    {
        "term": "Midline Shift",
        "aliases": ["No Midline Shift"],
        "abbreviation": None,
        "full_form": "Cerebral Midline Shift",
        "category": "Radiology & Imaging",
        "body_system": "Brain & Nervous System",
        "pronunciation": "mid-lyne shift",
        "source": "RadiologyInfo / RSNA",
        "en": {
            "meaning": "Describes whether the central structures of the brain sit normally in the middle ('no midline shift' means centred and normal).",
            "purpose": "Important safety check on every brain CT or MRI report."
        },
        "kn": {
            "meaning": "ಮೆದುಳಿನ ಮಧ್ಯದ ರಚನೆಗಳು ಸರಿಯಾಗಿ ಮಧ್ಯಭಾಗದಲ್ಲಿವೆಯೇ ಎಂಬುದನ್ನು ತಿಳಿಸುತ್ತದೆ ('ನೋ ಮಿಡ್‌ಲೈನ್ ಶಿಫ್ಟ್' ಎಂದರೆ ಸಾಮಾನ್ಯವಾಗಿದೆ).",
            "purpose": "ಮೆದುಳಿನ ಸ್ಕ್ಯಾನ್‌ನಲ್ಲಿ ಮಧ್ಯದ ಸಮತೋಲನವನ್ನು ಪರೀಕ್ಷಿಸಲು."
        },
        "hi": {
            "meaning": "बताता है कि मस्तिष्क की केंद्रीय संरचनाएं बीच में सामान्य स्थिति में हैं या नहीं ('नो मिडलाइन शिफ्ट' का अर्थ सामान्य है)।",
            "purpose": "हर ब्रेन सीटी या एमआरआई रिपोर्ट में महत्वपूर्ण जांच।"
        }
    },
    {
        "term": "Haemorrhage",
        "aliases": ["Hemorrhage", "Intracranial Hemorrhage", "Bleed"],
        "abbreviation": None,
        "full_form": "Haemorrhage",
        "category": "Radiology & Imaging",
        "body_system": "Brain & Nervous System",
        "pronunciation": "hem-uh-rij",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Bleeding inside tissues or a body cavity. Reports often state 'no evidence of haemorrhage' to confirm absence of bleeding.",
            "purpose": "Critical check on CT/MRI scans."
        },
        "kn": {
            "meaning": "ದೇಹದ ಒಳಭಾಗದಲ್ಲಿನ ರಕ್ತಸ್ರಾವ. 'ನೋ ಎವಿಡೆನ್ಸ್ ಆಫ್ ಹ್ಯಾಮರೇಜ್' ಎಂದರೆ ಯಾವುದೇ ರಕ್ತಸ್ರಾವ ಕಂಡುಬಂದಿಲ್ಲ ಎಂದರ್ಥ.",
            "purpose": "ಸ್ಕ್ಯಾನ್‌ನಲ್ಲಿ ರಕ್ತಸ್ರಾವವಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "ऊतकों के भीतर रक्तस्राव। रिपोर्ट में 'नो एविडेंस ऑफ हेमरेज' का अर्थ है कि कोई रक्तस्राव नहीं मिला।",
            "purpose": "सीटी/एमआरआई स्कैन में महत्वपूर्ण जांच।"
        }
    },
    {
        "term": "Infarct",
        "aliases": ["Infarction", "Acute Infarct"],
        "abbreviation": None,
        "full_form": "Tissue Infarction",
        "category": "Radiology & Imaging",
        "body_system": "Brain & Nervous System",
        "pronunciation": "in-farkt",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "An area of tissue affected by blocked blood flow. Reports frequently note 'no acute infarct' to confirm none was seen.",
            "purpose": "Checked on brain MRI/CT and cardiac evaluations."
        },
        "kn": {
            "meaning": "ರಕ್ತ ಹರಿವಿನ ಅಡಚಣೆಯಿಂದ ಪ್ರಭಾವಿತವಾದ ಅಂಗಾಂಶದ ಪ್ರದೇಶ. 'ನೋ ಅಕ್ಯೂಟ್ ಇನ್‌ಫಾರ್ಕ್ಟ್' ಎಂದರೆ ಅಂತಹ ತೊಂದರೆ ಕಂಡುಬಂದಿಲ್ಲ ಎಂದರ್ಥ.",
            "purpose": "ಮೆದುಳು ಅಥವಾ ಹೃದಯದ ಸ್ಕ್ಯಾನ್‌ನಲ್ಲಿ ಪರಿಶೀಲಿಸಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "रक्त प्रवाह रुकने से प्रभावित ऊतक का क्षेत्र। 'नो एक्यूट इन्फार्क्ट' का अर्थ है कि ऐसा कोई नया बदलाव नहीं दिखा।",
            "purpose": "ब्रेन एमआरआई/सीटी और हृदय मूल्यांकन में जांचा जाता है।"
        }
    },
    {
        "term": "Degenerative Changes",
        "aliases": ["Spondylosis", "Osteoarthritis"],
        "abbreviation": None,
        "full_form": "Degenerative Joint / Spine Changes",
        "category": "Radiology & Imaging",
        "body_system": "Skeletal System",
        "pronunciation": "dih-jen-er-uh-tiv",
        "source": "NIAMS (NIH)",
        "en": {
            "meaning": "Gradual wear-and-tear changes in bones, joints, or spinal discs that commonly develop with age.",
            "purpose": "Common X-ray or MRI finding in adults."
        },
        "kn": {
            "meaning": "ವಯಸ್ಸಾದಂತೆ ಮೂಳೆಗಳು, ಕೀಲುಗಳು ಅಥವಾ ಬೆನ್ನುಮೂಳೆಯಲ್ಲಿ ಕಂಡುಬರುವ ಸಹಜ ಸವೆತದ ಬದಲಾವಣೆಗಳು.",
            "purpose": "ಎಕ್ಸ್-ರೇ ಮತ್ತು ಎಂಆರ್‌ಐ ವರದಿಗಳಲ್ಲಿ ಸಾಮಾನ್ಯವಾಗಿ ಉಲ್ಲೇಖಿಸಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "उम्र के साथ हड्डियों, जोड़ों या रीढ़ की हड्डी में होने वाले सामान्य घिसाव के बदलाव।",
            "purpose": "एक्स-रे या एमआरआई में सामान्य रूप से दिखने वाला अवलोकन।"
        }
    },
    {
        "term": "Osteophyte",
        "aliases": ["Osteophytes", "Bone Spur"],
        "abbreviation": None,
        "full_form": "Osteophyte (Bone Spur)",
        "category": "Radiology & Imaging",
        "body_system": "Skeletal System",
        "pronunciation": "os-tee-oh-fyt",
        "source": "NIAMS (NIH)",
        "en": {
            "meaning": "A small, smooth bony projection that forms along joint edges as part of wear-and-tear remodeling.",
            "purpose": "Commonly described on spine or knee X-rays."
        },
        "kn": {
            "meaning": "ಕೀಲುಗಳ ಅಂಚಿನಲ್ಲಿ ಮೂಳೆಯ ಸಣ್ಣ ಬೆಳವಣಿಗೆ (ಬೋನ್ ಸ್ಪರ್).",
            "purpose": "ಬೆನ್ನುಮೂಳೆ ಅಥವಾ ಮಂಡಿಯ ಎಕ್ಸ್-ರೇ ವರದಿಯಲ್ಲಿ ವಿವರಿಸಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "जोड़ों के किनारों पर बनने वाला छोटा हड्डी का उभार (बोन स्पर)।",
            "purpose": "रीढ़ या घुटने के एक्स-रे में अक्सर वर्णित।"
        }
    },
    {
        "term": "Bilateral",
        "aliases": ["B/L"],
        "abbreviation": "B/L",
        "full_form": "Bilateral",
        "category": "Report Structure",
        "body_system": "General",
        "pronunciation": "by-lat-er-ul",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Referring to both sides of the body (left and right), such as both lungs or both kidneys.",
            "purpose": "Directional term used throughout clinical and imaging reports."
        },
        "kn": {
            "meaning": "ದೇಹದ ಎರಡೂ ಬದಿಗಳಿಗೆ (ಎಡ ಮತ್ತು ಬಲ) ಸಂಬಂಧಿಸಿದ.",
            "purpose": "ಎರಡೂ ಶ್ವಾಸಕೋಶಗಳು ಅಥವಾ ಮೂತ್ರಪಿಂಡಗಳನ್ನು ಉಲ್ಲೇಖಿಸಲು ಬಳಸಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "शरीर के दोनों तरफ (बाएं और दाएं) से संबंधित।",
            "purpose": "दोनों फेफड़ों या दोनों गुर्दों को दर्शाने वाला दिशात्मक शब्द।"
        }
    },
    {
        "term": "Unilateral",
        "aliases": [],
        "abbreviation": None,
        "full_form": "Unilateral",
        "category": "Report Structure",
        "body_system": "General",
        "pronunciation": "yoo-nih-lat-er-ul",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Involving only one side of the body (either left or right).",
            "purpose": "Directional term specifying side in reports."
        },
        "kn": {
            "meaning": "ದೇಹದ ಕೇವಲ ಒಂದು ಬದಿಗೆ (ಎಡ ಅಥವಾ ಬಲ) ಸಂಬಂಧಿಸಿದ.",
            "purpose": "ವರದಿಯಲ್ಲಿ ಒಂದು ಬದಿಯನ್ನು ಸೂಚಿಸಲು."
        },
        "hi": {
            "meaning": "शरीर के केवल एक तरफ (बाएं या दाएं) से संबंधित।",
            "purpose": "रिपोर्ट में एक पक्ष को निर्दिष्ट करने वाला शब्द।"
        }
    },
    {
        "term": "Anterior / Posterior",
        "aliases": ["Anterior", "Posterior"],
        "abbreviation": None,
        "full_form": "Anterior (Front) / Posterior (Back)",
        "category": "Report Structure",
        "body_system": "General",
        "pronunciation": "an-teer-ee-er / pos-teer-ee-er",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Anterior means toward the front of the body; posterior means toward the back.",
            "purpose": "Anatomical position terms used in scan reports."
        },
        "kn": {
            "meaning": "ಆಂಟೀರಿಯರ್ ಎಂದರೆ ದೇಹದ ಮುಂಭಾಗ; ಪೋಸ್ಟೀರಿಯರ್ ಎಂದರೆ ಹಿಂಭಾಗ.",
            "purpose": "ಸ್ಕ್ಯಾನ್ ವರದಿಯಲ್ಲಿ ಸ್ಥಳವನ್ನು ಸೂಚಿಸುವ ಪದಗಳು."
        },
        "hi": {
            "meaning": "एंटीरियर का अर्थ शरीर के आगे की ओर और पोस्टीरियर का अर्थ पीछे की ओर होता है।",
            "purpose": "स्कैन रिपोर्ट में स्थान बताने वाले शब्द।"
        }
    },
    {
        "term": "Superior / Inferior",
        "aliases": ["Superior", "Inferior"],
        "abbreviation": None,
        "full_form": "Superior (Upper) / Inferior (Lower)",
        "category": "Report Structure",
        "body_system": "General",
        "pronunciation": "soo-peer-ee-er / in-feer-ee-er",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Superior means higher up (toward the head); inferior means lower down (toward the feet).",
            "purpose": "Anatomical direction terms in imaging."
        },
        "kn": {
            "meaning": "ಸುಪೀರಿಯರ್ ಎಂದರೆ ಮೇಲ್ಭಾಗ; ಇನ್ಫೀರಿಯರ್ ಎಂದರೆ ಕೆಳಭಾಗ.",
            "purpose": "ಅಂಗಗಳ ಸ್ಥಾನವನ್ನು ವಿವರಿಸುವ ಪದಗಳು."
        },
        "hi": {
            "meaning": "सुपीरियर का अर्थ ऊपर की ओर और इन्फीरियर का अर्थ नीचे की ओर होता है।",
            "purpose": "इमेजिंग में दिशा बताने वाले शब्द।"
        }
    },
    {
        "term": "Prostate Specific Antigen",
        "aliases": ["PSA", "Total PSA"],
        "abbreviation": "PSA",
        "full_form": "Prostate-Specific Antigen",
        "category": "Specialised Markers",
        "body_system": "General",
        "pronunciation": "pee-es-ay",
        "source": "NCI (NIH)",
        "en": {
            "meaning": "A protein produced by cells of the prostate gland.",
            "purpose": "Evaluated in prostate health screening and follow-up."
        },
        "kn": {
            "meaning": "ಪ್ರೋಸ್ಟೇಟ್ ಗ್ರಂಥಿಯ ಕಣಗಳಿಂದ ಉತ್ಪತ್ತಿಯಾಗುವ ಪ್ರೋಟೀನ್.",
            "purpose": "ಪ್ರೋಸ್ಟೇಟ್ ಆರೋಗ್ಯ ಪರೀಕ್ಷೆಯಲ್ಲಿ ಬಳಸಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "प्रोस्टेट ग्रंथि की कोशिकाओं द्वारा निर्मित एक प्रोटीन।",
            "purpose": "प्रोस्टेट स्वास्थ्य जांच में मूल्यांकन किया जाता है।"
        }
    },
    {
        "term": "High-Sensitivity CRP",
        "aliases": ["hsCRP", "hs-CRP"],
        "abbreviation": "hs-CRP",
        "full_form": "High-Sensitivity C-Reactive Protein",
        "category": "Cardiac Markers",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "aych-es see-ar-pee",
        "source": "AHA / MedlinePlus",
        "en": {
            "meaning": "Measures very low levels of C-reactive protein to assess subtle vascular inflammation.",
            "purpose": "Often checked alongside lipid profiles."
        },
        "kn": {
            "meaning": "ರಕ್ತನಾಳಗಳಲ್ಲಿನ ಸೂಕ್ಷ್ಮ ಉರಿಯೂತವನ್ನು ಅಳೆಯುವ ಸಿ-ರಿಯಾಕ್ಟಿವ್ ಪ್ರೋಟೀನ್ ಪರೀಕ್ಷೆ.",
            "purpose": "ಲಿಪಿಡ್ ಪ್ರೊಫೈಲ್ ಜೊತೆಗೆ ಹೃದಯದ ಆರೋಗ್ಯ ಮೌಲ್ಯಮಾಪನಕ್ಕೆ."
        },
        "hi": {
            "meaning": "रक्त वाहिकाओं में सूक्ष्म सूजन का आकलन करने के लिए सी-रिएक्टिव प्रोटीन के बहुत कम स्तर को मापता है।",
            "purpose": "अक्सर लिपिड प्रोफाइल के साथ जांचा जाता है।"
        }
    },
    {
        "term": "Urine pH",
        "aliases": ["pH (Urine)", "Reaction (Urine)"],
        "abbreviation": "pH",
        "full_form": "Urine pH",
        "category": "Urine Examination",
        "body_system": "Kidneys & Urinary System",
        "pronunciation": "pee-aych",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Shows how acidic or alkaline the urine is.",
            "purpose": "Part of routine urinalysis reflecting diet, metabolism, and stone risk."
        },
        "kn": {
            "meaning": "ಮೂತ್ರವು ಎಷ್ಟು ಆಮ್ಲೀಯ ಅಥವಾ ಕ್ಷಾರೀಯವಾಗಿದೆ ಎಂಬುದನ್ನು ತೋರಿಸುತ್ತದೆ.",
            "purpose": "ಸಾಮಾನ್ಯ ಮೂತ್ರ ಪರೀಕ್ಷೆಯ ಭಾಗವಾಗಿದೆ."
        },
        "hi": {
            "meaning": "दिखाता है कि मूत्र कितना अम्लीय या क्षारीय है।",
            "purpose": "नियमित मूत्र विश्लेषण का हिस्सा है।"
        }
    },
    {
        "term": "Urine Epithelial Cells",
        "aliases": ["Epithelial Cells"],
        "abbreviation": None,
        "full_form": "Urine Epithelial Cells",
        "category": "Urine Examination",
        "body_system": "Kidneys & Urinary System",
        "pronunciation": "ep-ih-thee-lee-ul sels",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Surface lining cells from the urinary tract; a few are normal, while many may reflect sample contamination or irritation.",
            "purpose": "Helps assess sample cleanliness and urinary lining shedding."
        },
        "kn": {
            "meaning": "ಮೂತ್ರನಾಳದ ಒಳಪದರದ ಕಣಗಳು; ಕೆಲವು ಕಣಗಳು ಸಾಮಾನ್ಯವಾಗಿರುತ್ತವೆ.",
            "purpose": "ಮೂತ್ರದ ಮಾದರಿಯ ಗುಣಮಟ್ಟವನ್ನು ಪರೀಕ್ಷಿಸಲು."
        },
        "hi": {
            "meaning": "मूत्र पथ की सतही परत की कोशिकाएं; कुछ कोशिकाएं सामान्य होती हैं।",
            "purpose": "मूत्र नमूने की स्वच्छता का आकलन करने में मदद करता है।"
        }
    },
    {
        "term": "Non-HDL Cholesterol",
        "aliases": ["Non HDL", "Non-HDL-C"],
        "abbreviation": "Non-HDL",
        "full_form": "Non-HDL Cholesterol",
        "category": "Lipid Profile",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "non aych-dee-el",
        "source": "NHLBI (NIH)",
        "en": {
            "meaning": "Total cholesterol minus HDL cholesterol, representing all cholesterol types that can build up in arteries.",
            "purpose": "Comprehensive lipid marker used alongside LDL."
        },
        "kn": {
            "meaning": "ಒಟ್ಟು ಕೊಲೆಸ್ಟ್ರಾಲ್‌ನಿಂದ HDL ಕಳೆದ ನಂತರ ಉಳಿಯುವ ಕೊಲೆಸ್ಟ್ರಾಲ್ ಪ್ರಮಾಣ.",
            "purpose": "ಹೃದಯದ ಕೊಬ್ಬಿನ ಮೌಲ್ಯಮಾಪನಕ್ಕೆ."
        },
        "hi": {
            "meaning": "कुल कोलेस्ट्रॉल में से HDL कोलेस्ट्रॉल घटाने पर प्राप्त मान।",
            "purpose": "LDL के साथ उपयोग किया जाने वाला व्यापक लिपिड संकेतक।"
        }
    },
    {
        "term": "Cholesterol / HDL Ratio",
        "aliases": ["TC/HDL Ratio", "Total Cholesterol/HDL Ratio"],
        "abbreviation": "TC/HDL",
        "full_form": "Total Cholesterol to HDL Ratio",
        "category": "Lipid Profile",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "koh-les-tuh-rol ray-shee-oh",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Compares total blood cholesterol to protective HDL cholesterol.",
            "purpose": "Provides context for overall cholesterol balance."
        },
        "kn": {
            "meaning": "ಒಟ್ಟು ಕೊಲೆಸ್ಟ್ರಾಲ್ ಮತ್ತು ಒಳ್ಳೆಯ HDL ಕೊಲೆಸ್ಟ್ರಾಲ್ ನಡುವಿನ ಅನುಪಾತ.",
            "purpose": "ಕೊಲೆಸ್ಟ್ರಾಲ್ ಸಮತೋಲನವನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳಲು."
        },
        "hi": {
            "meaning": "कुल रक्त कोलेस्ट्रॉल और सुरक्षात्मक HDL कोलेस्ट्रॉल की तुलना करता है।",
            "purpose": "समग्र कोलेस्ट्रॉल संतुलन का संदर्भ प्रदान करता है।"
        }
    },
    {
        "term": "Mean Platelet Volume",
        "aliases": ["MPV"],
        "abbreviation": "MPV",
        "full_form": "Mean Platelet Volume",
        "category": "Complete Blood Count",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "em-pee-vee",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Measures the average size of platelets in the blood.",
            "purpose": "Reviewed alongside platelet count to understand platelet turnover."
        },
        "kn": {
            "meaning": "ರಕ್ತದಲ್ಲಿನ ಪ್ಲೇಟ್‌ಲೆಟ್ ಕಣಗಳ ಸರಾಸರಿ ಗಾತ್ರ.",
            "purpose": "ಪ್ಲೇಟ್‌ಲೆಟ್ ಉತ್ಪಾದನೆಯನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳಲು."
        },
        "hi": {
            "meaning": "रक्त में प्लेटलेट्स के औसत आकार को मापता है।",
            "purpose": "प्लेटलेट गिनती के साथ समीक्षा की जाती है।"
        }
    },
    {
        "term": "Anti-TPO Antibodies",
        "aliases": ["TPO Ab", "Thyroid Peroxidase Antibody"],
        "abbreviation": "Anti-TPO",
        "full_form": "Thyroid Peroxidase Antibodies",
        "category": "Thyroid Profile",
        "body_system": "Thyroid & Endocrine",
        "pronunciation": "an-tee tee-pee-oh",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Immune antibodies directed against a thyroid enzyme; checked when investigating autoimmune thyroid conditions.",
            "purpose": "Helps clarify causes of hypothyroidism or hyperthyroidism."
        },
        "kn": {
            "meaning": "ಥೈರಾಯ್ಡ್ ಗ್ರಂಥಿಯ ಕಿಣ್ವದ ವಿರುದ್ಧದ ಪ್ರತಿಕಾಯಗಳು.",
            "purpose": "ಆಟೋಇಮ್ಯೂನ್ ಥೈರಾಯ್ಡ್ ಸ್ಥಿತಿಗಳನ್ನು ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "थायरॉयड एंजाइम के खिलाफ प्रतिरक्षा एंटीबॉडी; ऑटोइम्यून थायरॉयड स्थितियों की जांच में देखा जाता है।",
            "purpose": "थायरॉयड असंतुलन के कारण को स्पष्ट करने में मदद करता है।"
        }
    },
    {
        "term": "Goitre",
        "aliases": ["Goiter", "Thyromegaly"],
        "abbreviation": None,
        "full_form": "Goitre (Enlarged Thyroid Gland)",
        "category": "Thyroid Profile",
        "body_system": "Thyroid & Endocrine",
        "pronunciation": "goy-ter",
        "source": "NIDDK (NIH)",
        "en": {
            "meaning": "An enlargement of the thyroid gland in the front of the neck.",
            "purpose": "Clinical or ultrasound finding reviewed with TSH and T4."
        },
        "kn": {
            "meaning": "ಕುತ್ತಿಗೆಯ ಮುಂಭಾಗದಲ್ಲಿರುವ ಥೈರಾಯ್ಡ್ ಗ್ರಂಥಿಯ ಗಾತ್ರ ಹೆಚ್ಚಾಗಿರುವುದು.",
            "purpose": "ಥೈರಾಯ್ಡ್ ಗ್ರಂಥಿಯ ಗಾತ್ರವನ್ನು ವಿವರಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "गर्दन के आगे के हिस्से में थायरॉयड ग्रंथि का बड़ा होना।",
            "purpose": "TSH और T4 के साथ देखा जाने वाला नैदानिक या अल्ट्रासाउंड निष्कर्ष।"
        }
    },
    {
        "term": "Insulin (Fasting)",
        "aliases": ["Fasting Insulin", "Serum Insulin"],
        "abbreviation": "INS",
        "full_form": "Fasting Serum Insulin",
        "category": "Blood Sugar",
        "body_system": "Endocrine & Metabolic",
        "pronunciation": "in-syoo-lin",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A hormone made by the pancreas that helps move sugar from the blood into cells for energy.",
            "purpose": "Evaluates insulin production and insulin resistance."
        },
        "kn": {
            "meaning": "ರಕ್ತದಿಂದ ಸಕ್ಕರೆಯನ್ನು ಕಣಗಳಿಗೆ ಸಾಗಿಸಲು ಮೇದೋಜ್ಜೀರಕ ಗ್ರಂಥಿ ಉತ್ಪಾದಿಸುವ ಹಾರ್ಮೋನ್.",
            "purpose": "ಇನ್ಸುಲಿನ್ ಉತ್ಪಾದನೆ ಮತ್ತು ಪ್ರತಿರೋಧವನ್ನು ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "अग्न्याशय द्वारा निर्मित एक हार्मोन जो रक्त से शुगर को कोशिकाओं तक ले जाने में मदद करता है।",
            "purpose": "इंसुलिन उत्पादन और प्रतिरोध का मूल्यांकन करने के लिए।"
        }
    },
    {
        "term": "HOMA-IR",
        "aliases": ["Insulin Resistance Index"],
        "abbreviation": "HOMA-IR",
        "full_form": "Homeostatic Model Assessment for Insulin Resistance",
        "category": "Blood Sugar",
        "body_system": "Endocrine & Metabolic",
        "pronunciation": "hoh-muh eye-ar",
        "source": "Endocrine Society / NIH",
        "en": {
            "meaning": "A calculated value using fasting glucose and fasting insulin to estimate how effectively cells respond to insulin.",
            "purpose": "Helps assess insulin sensitivity."
        },
        "kn": {
            "meaning": "ಉಪವಾಸದ ಸಕ್ಕರೆ ಮತ್ತು ಇನ್ಸುಲಿನ್ ಮಟ್ಟದಿಂದ ಲೆಕ್ಕಹಾಕಲಾಗುವ ಇನ್ಸುಲಿನ್ ಪ್ರತಿರೋಧದ ಸೂಚ್ಯಂಕ.",
            "purpose": "ಇನ್ಸುಲಿನ್ ಸೂಕ್ಷ್ಮತೆಯನ್ನು ಅಳೆಯಲು."
        },
        "hi": {
            "meaning": "फास्टिंग ग्लूकोज और इंसुलिन का उपयोग करके गणना किया गया मान जो इंसुलिन के प्रति कोशिकाओं की प्रतिक्रिया दर्शाता है।",
            "purpose": "इंसुलिन संवेदनशीलता का आकलन करने में मदद करता है।"
        }
    },
    {
        "term": "Bile Duct",
        "aliases": ["CBD", "Common Bile Duct"],
        "abbreviation": "CBD",
        "full_form": "Common Bile Duct",
        "category": "Radiology & Imaging",
        "body_system": "Liver & Digestive System",
        "pronunciation": "byle dukt",
        "source": "NIDDK (NIH)",
        "en": {
            "meaning": "A small tube that carries bile from the liver and gallbladder into the small intestine to help digest fats.",
            "purpose": "Measured on abdominal ultrasound to confirm bile flows smoothly without blockage."
        },
        "kn": {
            "meaning": "ಯಕೃತ್ತು ಮತ್ತು ಪಿತ್ತಕೋಶದಿಂದ ಪಿತ್ತರಸವನ್ನು ಸಣ್ಣ ಕರುಳಿಗೆ ಸಾಗಿಸುವ ನಾಳ.",
            "purpose": "ಪಿತ್ತರಸದ ಹರಿವು ಸುಗಮವಾಗಿದೆಯೇ ಎಂದು ಅಲ್ಟ್ರಾಸೌಂಡ್‌ನಲ್ಲಿ ಪರಿಶೀಲಿಸಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "एक छोटी नली जो लिवर और पित्ताशय से पित्त को छोटी आंत तक ले जाती है।",
            "purpose": "पित्त के सुचारु प्रवाह की पुष्टि के लिए अल्ट्रासाउंड में मापा जाता है।"
        }
    },
    {
        "term": "Portal Vein",
        "aliases": ["Hepatic Portal Vein"],
        "abbreviation": "PV",
        "full_form": "Hepatic Portal Vein",
        "category": "Radiology & Imaging",
        "body_system": "Liver & Digestive System",
        "pronunciation": "por-tul vayn",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "The large blood vessel that carries nutrient-rich blood from the digestive organs to the liver.",
            "purpose": "Checked on liver ultrasound or Doppler for normal diameter and flow."
        },
        "kn": {
            "meaning": "ಜೀರ್ಣಾಂಗಗಳಿಂದ ಪೋಷಕಾಂಶಯುಕ್ತ ರಕ್ತವನ್ನು ಯಕೃತ್ತಿಗೆ ಸಾಗಿಸುವ ಪ್ರಮುಖ ರಕ್ತನಾಳ.",
            "purpose": "ಯಕೃತ್ತಿನ ಅಲ್ಟ್ರಾಸೌಂಡ್‌ನಲ್ಲಿ ರಕ್ತದ ಹರಿವನ್ನು ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "एक बड़ी रक्त वाहिका जो पाचन अंगों से पोषक तत्वों से भरपूर रक्त को लिवर तक ले जाती है।",
            "purpose": "सामान्य प्रवाह के लिए लिवर अल्ट्रासाउंड में जांचा जाता है।"
        }
    },
    {
        "term": "Ascites",
        "aliases": ["Free Fluid in Abdomen", "Peritoneal Fluid"],
        "abbreviation": None,
        "full_form": "Ascites",
        "category": "Radiology & Imaging",
        "body_system": "Liver & Digestive System",
        "pronunciation": "uh-sy-teez",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Abnormal accumulation of fluid inside the abdominal cavity. Ultrasound reports often state 'no free fluid' when absent.",
            "purpose": "Checked on abdominal ultrasound."
        },
        "kn": {
            "meaning": "ಹೊಟ್ಟೆಯ ಕುಳಿಯಲ್ಲಿ ಹೆಚ್ಚುವರಿ ದ್ರವ ಸಂಗ್ರಹವಾಗುವುದು. 'ನೋ ಫ್ರೀ ಫ್ಲೂಯಿಡ್' ಎಂದರೆ ಅಂತಹ ದ್ರವವಿಲ್ಲ ಎಂದರ್ಥ.",
            "purpose": "ಹೊಟ್ಟೆಯ ಅಲ್ಟ್ರಾಸೌಂಡ್ ವರದಿಯಲ್ಲಿ ಸಾಮಾನ್ಯವಾಗಿ ಪರಿಶೀಲಿಸಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "पेट की गुहा के भीतर तरल का असामान्य जमाव। 'नो फ्री फ्लूइड' का अर्थ है कि कोई अतिरिक्त तरल नहीं है।",
            "purpose": "पेट के अल्ट्रासाउंड में जांचा जाता है।"
        }
    },
    {
        "term": "Cortical-Medullary Differentiation",
        "aliases": ["CMD", "Corticomedullary Differentiation"],
        "abbreviation": "CMD",
        "full_form": "Corticomedullary Differentiation",
        "category": "Radiology & Imaging",
        "body_system": "Kidneys & Urinary System",
        "pronunciation": "kor-tih-koh-med-yoo-ler-ee",
        "source": "RadiologyInfo / RSNA",
        "en": {
            "meaning": "Describes the clear visible distinction between the outer and inner layers of the kidney on ultrasound ('maintained' is normal).",
            "purpose": "Standard kidney ultrasound marker of healthy renal structure."
        },
        "kn": {
            "meaning": "ಅಲ್ಟ್ರಾಸೌಂಡ್‌ನಲ್ಲಿ ಮೂತ್ರಪಿಂಡದ ಹೊರ ಮತ್ತು ಒಳ ಪದರಗಳ ನಡುವಿನ ಸ್ಪಷ್ಟ ವ್ಯತ್ಯಾಸ ('ಮೇಂಟೇನ್ಡ್' ಎಂದರೆ ಸಾಮಾನ್ಯವಾಗಿದೆ).",
            "purpose": "ಮೂತ್ರಪಿಂಡದ ಆರೋಗ್ಯಕರ ರಚನೆಯನ್ನು ಸೂಚಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "अल्ट्रासाउंड पर गुर्दे की बाहरी और भीतरी परतों के बीच स्पष्ट अंतर ('मेंटेन्ड' का अर्थ सामान्य है)।",
            "purpose": "स्वस्थ गुर्दे की संरचना का मानक अल्ट्रासाउंड संकेतक।"
        }
    },
    {
        "term": "Post-Void Residual Volume",
        "aliases": ["PVR", "Post Void Residual"],
        "abbreviation": "PVR",
        "full_form": "Post-Void Residual Urine Volume",
        "category": "Radiology & Imaging",
        "body_system": "Kidneys & Urinary System",
        "pronunciation": "pohst-voyd rih-zid-yoo-ul",
        "source": "NIDDK (NIH)",
        "en": {
            "meaning": "The amount of urine remaining in the bladder right after urinating.",
            "purpose": "Checks how completely the bladder empties."
        },
        "kn": {
            "meaning": "ಮೂತ್ರ ವಿಸರ್ಜನೆಯ ನಂತರ ಮೂತ್ರಕೋಶದಲ್ಲಿ ಉಳಿಯುವ ಮೂತ್ರದ ಪ್ರಮಾಣ.",
            "purpose": "ಮೂತ್ರಕೋಶವು ಎಷ್ಟು ಸಂಪೂರ್ಣವಾಗಿ ಖಾಲಿಯಾಗುತ್ತದೆ ಎಂದು ತಿಳಿಯಲು."
        },
        "hi": {
            "meaning": "पेशाब करने के तुरंत बाद मूत्राशय में बचे मूत्र की मात्रा।",
            "purpose": "यह जांचता है कि मूत्राशय कितनी पूरी तरह खाली होता है।"
        }
    },
    {
        "term": "Prostate Volume",
        "aliases": ["Prostate Size", "Prostatomegaly"],
        "abbreviation": None,
        "full_form": "Prostate Gland Volume",
        "category": "Radiology & Imaging",
        "body_system": "Kidneys & Urinary System",
        "pronunciation": "pros-tayt vol-yoom",
        "source": "NIDDK (NIH)",
        "en": {
            "meaning": "The measured size of the prostate gland on pelvic ultrasound.",
            "purpose": "Assesses whether the prostate is normal in size or enlarged."
        },
        "kn": {
            "meaning": "ಅಲ್ಟ್ರಾಸೌಂಡ್‌ನಲ್ಲಿ ಅಳೆಯಲಾದ ಪ್ರೋಸ್ಟೇಟ್ ಗ್ರಂಥಿಯ ಗಾತ್ರ.",
            "purpose": "ಪ್ರೋಸ್ಟೇಟ್ ಗ್ರಂಥಿಯ ಗಾತ್ರ ಸಾಮಾನ್ಯವಾಗಿದೆಯೇ ಎಂದು ತಿಳಿಯಲು."
        },
        "hi": {
            "meaning": "पेल्विक अल्ट्रासाउंड पर प्रोस्टेट ग्रंथि का मापा गया आकार।",
            "purpose": "यह आकलन करता है कि प्रोस्टेट का आकार सामान्य है या बढ़ा हुआ।"
        }
    },
    {
        "term": "Ejection Fraction",
        "aliases": ["LVEF", "EF"],
        "abbreviation": "LVEF / EF",
        "full_form": "Left Ventricular Ejection Fraction",
        "category": "Cardiac Markers",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "ee-jek-shun frak-shun",
        "source": "AHA / NHLBI",
        "en": {
            "meaning": "The percentage of blood the heart's main pumping chamber pushes out with each heartbeat.",
            "purpose": "Key echocardiogram measure of heart pumping strength."
        },
        "kn": {
            "meaning": "ಪ್ರತಿ ಹೃದಯ ಬಡಿತದಲ್ಲಿ ಹೃದಯದ ಮುಖ್ಯ ಕೋಣೆಯು ಹೊರಹಾಕುವ ರಕ್ತದ ಶೇಕಡಾವಾರು ಪ್ರಮಾಣ.",
            "purpose": "ಹೃದಯದ ಪಂಪಿಂಗ್ ಸಾಮರ್ಥ್ಯವನ್ನು ಅಳೆಯುವ ಪ್ರಮುಖ ಪರೀಕ್ಷೆ."
        },
        "hi": {
            "meaning": "प्रत्येक धड़कन के साथ हृदय के मुख्य पंपिंग कक्ष द्वारा बाहर निकाले गए रक्त का प्रतिशत।",
            "purpose": "हृदय की पंपिंग शक्ति का प्रमुख इकोकार्डियोग्राम माप।"
        }
    },
    {
        "term": "Atherosclerosis",
        "aliases": ["Atheromatous Plaque"],
        "abbreviation": None,
        "full_form": "Atherosclerosis",
        "category": "Clinical Terminology",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "ath-er-oh-skluh-roh-sis",
        "source": "NHLBI (NIH)",
        "en": {
            "meaning": "Gradual buildup of fats, cholesterol, and calcium inside artery walls over time.",
            "purpose": "Describes plaque or vessel wall thickening on Doppler or CT studies."
        },
        "kn": {
            "meaning": "ಸಮಯ ಕಳೆದಂತೆ ರಕ್ತನಾಳಗಳ ಒಳಗಿನ ಗೋಡೆಗಳಲ್ಲಿ ಕೊಬ್ಬು ಮತ್ತು ಕ್ಯಾಲ್ಸಿಯಂ ಸಂಗ್ರಹವಾಗುವುದು.",
            "purpose": "ರಕ್ತನಾಳಗಳ ಗೋಡೆಯ ದಪ್ಪವನ್ನು ವಿವರಿಸುವ ವೈದ್ಯಕೀಯ ಪದ."
        },
        "hi": {
            "meaning": "समय के साथ धमनियों की दीवारों के अंदर वसा, कोलेस्ट्रॉल और कैल्शियम का धीरे-धीरे जमा होना।",
            "purpose": "डॉपलर या सीटी अध्ययन में धमनी की दीवार के मोटे होने का वर्णन करता है।"
        }
    },
    {
        "term": "Aneurysm",
        "aliases": ["Vascular Aneurysm"],
        "abbreviation": None,
        "full_form": "Aneurysm",
        "category": "Radiology & Imaging",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "an-yoo-riz-um",
        "source": "NHLBI (NIH)",
        "en": {
            "meaning": "A localized bulge or widening in the wall of a blood vessel. Reports frequently state 'no aneurysm' when vessels are uniform.",
            "purpose": "Checked on vascular CT/MRA scans."
        },
        "kn": {
            "meaning": "ರಕ್ತನಾಳದ ಗೋಡೆಯ ಒಂದು ಭಾಗದಲ್ಲಿ ಉಂಟಾಗುವ ಉಬ್ಬು. 'ನೋ ಅನ್ಯೂರಿಸಂ' ಎಂದರೆ ಅಂತಹ ಯಾವುದೇ ಸಮಸ್ಯೆ ಇಲ್ಲ ಎಂದರ್ಥ.",
            "purpose": "ರಕ್ತನಾಳಗಳ ಸ್ಕ್ಯಾನ್‌ನಲ್ಲಿ ಪರಿಶೀಲಿಸಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "रक्त वाहिका की दीवार में एक स्थानीय उभार। 'नो एन्यूरिज्म' का अर्थ है कि वाहिकाएं सामान्य हैं।",
            "purpose": "वैस्कुलर सीटी/एमआरए स्कैन में जांचा जाता है।"
        }
    },
    {
        "term": "Subcutaneous",
        "aliases": ["Subcutaneous Tissue"],
        "abbreviation": "SC",
        "full_form": "Subcutaneous Layer",
        "category": "Report Structure",
        "body_system": "General",
        "pronunciation": "sub-kyoo-tay-nee-us",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Located directly beneath the skin surface.",
            "purpose": "Anatomical layer term used in imaging and discharge notes."
        },
        "kn": {
            "meaning": "ಚರ್ಮದ ಮೇಲ್ಮೈಯ ನೇರ ಕೆಳಭಾಗದಲ್ಲಿರುವ ಪದರ.",
            "purpose": "ಸ್ಕ್ಯಾನ್ ವರದಿಯಲ್ಲಿ ಅಂಗಾಂಶದ ಪದರವನ್ನು ಸೂಚಿಸಲು."
        },
        "hi": {
            "meaning": "त्वचा की सतह के ठीक नीचे स्थित परत।",
            "purpose": "इमेजिंग और डिस्चार्ज नोट्स में प्रयुक्त शब्द।"
        }
    },
    {
        "term": "Intramuscular",
        "aliases": ["IM"],
        "abbreviation": "IM",
        "full_form": "Intramuscular",
        "category": "Report Structure",
        "body_system": "General",
        "pronunciation": "in-truh-mus-kyoo-ler",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Located within or administered into a muscle.",
            "purpose": "Used in scan descriptions or medication route documentation."
        },
        "kn": {
            "meaning": "ಸ್ನಾಯುವಿನ ಒಳಗೆ ಇರುವ ಅಥವಾ ನೀಡಲಾಗುವ.",
            "purpose": "ಸ್ಕ್ಯಾನ್ ಅಥವಾ ಚಿಕಿತ್ಸೆಯ ದಾಖಲೆಗಳಲ್ಲಿ ಬಳಸಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "मांसपेशी के भीतर स्थित या दिया जाने वाला।",
            "purpose": "स्कैन विवरण या दवा देने के तरीके में प्रयुक्त।"
        }
    },
    {
        "term": "Intravenous",
        "aliases": ["IV", "IV Contrast"],
        "abbreviation": "IV",
        "full_form": "Intravenous",
        "category": "Report Structure",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "in-truh-vee-nus",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Within or given into a vein (such as IV contrast dye during a CT/MRI scan).",
            "purpose": "Documents scan contrast protocol or hospital fluid administration."
        },
        "kn": {
            "meaning": "ರಕ್ತನಾಳದ (ಸಿರೆ) ಒಳಗೆ ನೀಡಲಾಗುವ (ಉದಾಹರಣೆಗೆ ಸ್ಕ್ಯಾನ್ ಕಾಂಟ್ರಾಸ್ಟ್ ದ್ರವ).",
            "purpose": "ಸ್ಕ್ಯಾನ್ ವಿಧಾನ ಅಥವಾ ಆಸ್ಪತ್ರೆ ದಾಖಲೆಗಳಲ್ಲಿ ಬಳಸಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "नस के भीतर या नस के माध्यम से दिया जाने वाला (जैसे सीटी/एमआरआई के दौरान IV कंट्रास्ट)।",
            "purpose": "स्कैन प्रोटोकॉल या अस्पताल के रिकॉर्ड में प्रयुक्त।"
        }
    },
    {
        "term": "Bronchitis / Bronchial Wall Thickening",
        "aliases": ["Bronchial Wall Thickening", "Peribronchial Thickening"],
        "abbreviation": None,
        "full_form": "Bronchial Wall Thickening",
        "category": "Radiology & Imaging",
        "body_system": "Lungs & Respiratory System",
        "pronunciation": "brong-kee-ul wawl thik-uh-ning",
        "source": "NHLBI (NIH)",
        "en": {
            "meaning": "Mild swelling or thickening of the airways in the lungs, commonly seen with airway irritation or cough.",
            "purpose": "Chest X-ray or CT observation."
        },
        "kn": {
            "meaning": "ಶ್ವಾಸಕೋಶದ ಗಾಳಿನಾಳಗಳ ಗೋಡೆಗಳು ಸ್ವಲ್ಪ ದಪ್ಪಗಾಗಿರುವುದು (ಸಾಮಾನ್ಯವಾಗಿ ಕೆಮ್ಮು ಅಥವಾ ಉರಿಯೂತದಲ್ಲಿ ಕಾಣಿಸುತ್ತದೆ).",
            "purpose": "ಎದೆಯ ಎಕ್ಸ್-ರೇ ವರದಿಯಲ್ಲಿ ಗಾಳಿನಾಳಗಳನ್ನು ವಿವರಿಸಲು."
        },
        "hi": {
            "meaning": "फेफड़ों के वायुमार्ग की दीवारों का हल्का मोटा होना, जो अक्सर खांसी या वायुमार्ग की जलन में दिखता है।",
            "purpose": "चेस्ट एक्स-रे या सीटी अवलोकन।"
        }
    },
    {
        "term": "Costophrenic Angle",
        "aliases": ["CP Angle", "Costophrenic Angles Clear"],
        "abbreviation": "CP Angle",
        "full_form": "Costophrenic Angle",
        "category": "Radiology & Imaging",
        "body_system": "Lungs & Respiratory System",
        "pronunciation": "kos-toh-fren-ik ang-gul",
        "source": "RadiologyInfo / RSNA",
        "en": {
            "meaning": "The sharp bottom corners where the ribs meet the diaphragm on a chest X-ray; 'clear' or 'sharp' means no fluid is pooled there.",
            "purpose": "Standard chest X-ray check for fluid around the lungs."
        },
        "kn": {
            "meaning": "ಎದೆಯ ಎಕ್ಸ್-ರೇಯಲ್ಲಿ ಪಕ್ಕೆಲುಬುಗಳು ಮತ್ತು ವಪೆ ಸೇರುವ ಕೆಳಗಿನ ಮೂಲೆಗಳು; 'ಕ್ಲಿಯರ್' ಎಂದರೆ ಅಲ್ಲಿ ದ್ರವ ಸಂಗ್ರಹವಿಲ್ಲ ಎಂದರ್ಥ.",
            "purpose": "ಶ್ವಾಸಕೋಶದ ಕೆಳಭಾಗದಲ್ಲಿ ದ್ರವವಿದೆಯೇ ಎಂದು ಪರೀಕ್ಷಿಸಲು."
        },
        "hi": {
            "meaning": "चेस्ट एक्स-रे पर वे निचले कोने जहां पसलियां डायाफ्राम से मिलती हैं; 'क्लियर' का अर्थ है कि वहां कोई तरल जमा नहीं है।",
            "purpose": "फेफड़ों के आसपास तरल की जांच के लिए मानक एक्स-रे अवलोकन।"
        }
    },
    {
        "term": "Hyperbilirubinaemia",
        "aliases": ["Hyperbilirubinemia", "Jaundice"],
        "abbreviation": None,
        "full_form": "Hyperbilirubinaemia",
        "category": "Clinical Terminology",
        "body_system": "Liver & Digestive System",
        "pronunciation": "hy-per-bil-ih-roo-bih-nee-mee-uh",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Higher-than-normal bilirubin pigment levels in the blood.",
            "purpose": "Clinical term corresponding to elevated bilirubin tests."
        },
        "kn": {
            "meaning": "ರಕ್ತದಲ್ಲಿ ಬಿಲಿರುಬಿನ್ ವರ್ಣದ್ರವ್ಯದ ಮಟ್ಟವು ಸಾಮಾನ್ಯಕ್ಕಿಂತ ಹೆಚ್ಚಾಗಿರುವ ಸ್ಥಿತಿ.",
            "purpose": "ಹೆಚ್ಚಿನ ಬಿಲಿರುಬಿನ್ ಮಟ್ಟವನ್ನು ವಿವರಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "रक्त में बिलीरुबिन का स्तर सामान्य से अधिक होना।",
            "purpose": "उच्च बिलीरुबिन परीक्षण परिणामों से संबंधित शब्द।"
        }
    },
    {
        "term": "Hypoalbuminaemia",
        "aliases": ["Hypoalbuminemia"],
        "abbreviation": None,
        "full_form": "Hypoalbuminaemia",
        "category": "Clinical Terminology",
        "body_system": "Liver & Digestive System",
        "pronunciation": "hy-poh-al-byoo-mih-nee-mee-uh",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Lower-than-expected levels of albumin protein in the blood.",
            "purpose": "Summary term when serum albumin is below the reference range."
        },
        "kn": {
            "meaning": "ರಕ್ತದಲ್ಲಿ ಅಲ್ಬುಮಿನ್ ಪ್ರೋಟೀನ್ ಮಟ್ಟವು ನಿರೀಕ್ಷಿತಕ್ಕಿಂತ ಕಡಿಮೆಯಾಗಿರುವುದು.",
            "purpose": "ಕಡಿಮೆ ಅಲ್ಬುಮಿನ್ ಮಟ್ಟವನ್ನು ಸೂಚಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "रक्त में एल्ब्यूमिन प्रोटीन का स्तर अपेक्षा से कम होना।",
            "purpose": "कम सीरम एल्ब्यूमिन को दर्शाने वाला शब्द।"
        }
    },
    {
        "term": "Hyperuricaemia",
        "aliases": ["Hyperuricemia"],
        "abbreviation": None,
        "full_form": "Hyperuricaemia",
        "category": "Clinical Terminology",
        "body_system": "Kidneys & Urinary System",
        "pronunciation": "hy-per-yoor-ih-see-mee-uh",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Higher-than-normal uric acid levels in the blood.",
            "purpose": "Describes elevated serum uric acid."
        },
        "kn": {
            "meaning": "ರಕ್ತದಲ್ಲಿ ಯೂರಿಕ್ ಆಸಿಡ್ ಮಟ್ಟವು ಸಾಮಾನ್ಯಕ್ಕಿಂತ ಹೆಚ್ಚಾಗಿರುವುದು.",
            "purpose": "ಹೆಚ್ಚಿನ ಯೂರಿಕ್ ಆಸಿಡ್ ಮಟ್ಟವನ್ನು ವಿವರಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "रक्त में यूरिक एसिड का स्तर सामान्य से अधिक होना।",
            "purpose": "बढ़े हुए सीरम यूरिक एसिड को दर्शाता है।"
        }
    },
    {
        "term": "Azotaemia",
        "aliases": ["Azotemia", "Uraemia"],
        "abbreviation": None,
        "full_form": "Azotaemia",
        "category": "Clinical Terminology",
        "body_system": "Kidneys & Urinary System",
        "pronunciation": "az-oh-tee-mee-uh",
        "source": "NIDDK (NIH)",
        "en": {
            "meaning": "Elevated nitrogen waste products (such as urea and creatinine) in the blood.",
            "purpose": "Describes reduced kidney waste clearance or dehydration effects."
        },
        "kn": {
            "meaning": "ರಕ್ತದಲ್ಲಿ ಯೂರಿಯಾ ಮತ್ತು ಕ್ರಿಯೇಟಿನೈನ್ ನಂತಹ ನೈಟ್ರೋಜನ್ ತ್ಯಾಜ್ಯಗಳ ಮಟ್ಟ ಹೆಚ್ಚಾಗಿರುವುದು.",
            "purpose": "ಮೂತ್ರಪಿಂಡದ ಶೋಧನೆ ಒತ್ತಡವನ್ನು ವಿವರಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "रक्त में यूरिया और क्रिएटिनिन जैसे नाइट्रोजन अपशिष्ट उत्पादों का स्तर बढ़ना।",
            "purpose": "गुर्दे की कार्यप्रणाली या निर्जलीकरण के प्रभावों को दर्शाता है।"
        }
    },
    {
        "term": "Hyponatraemia",
        "aliases": ["Hyponatremia"],
        "abbreviation": None,
        "full_form": "Hyponatraemia",
        "category": "Clinical Terminology",
        "body_system": "Kidneys & Urinary System",
        "pronunciation": "hy-poh-nuh-tree-mee-uh",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Blood sodium level is lower than the expected reference range.",
            "purpose": "Describes low serum sodium."
        },
        "kn": {
            "meaning": "ರಕ್ತದಲ್ಲಿ ಸೋಡಿಯಂ ಮಟ್ಟವು ಸಾಮಾನ್ಯಕ್ಕಿಂತ ಕಡಿಮೆಯಾಗಿರುವುದು.",
            "purpose": "ಕಡಿಮೆ ಸೋಡಿಯಂ ಮಟ್ಟವನ್ನು ಸೂಚಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "रक्त में सोडियम का स्तर सामान्य से कम होना।",
            "purpose": "कम सीरम सोडियम को दर्शाने वाला शब्द।"
        }
    },
    {
        "term": "Hyperkalaemia",
        "aliases": ["Hyperkalemia"],
        "abbreviation": None,
        "full_form": "Hyperkalaemia",
        "category": "Clinical Terminology",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "hy-per-kuh-lee-mee-uh",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Blood potassium level is higher than the expected reference range.",
            "purpose": "Describes elevated serum potassium, important for heart and kidney review."
        },
        "kn": {
            "meaning": "ರಕ್ತದಲ್ಲಿ ಪೊಟ್ಯಾಸಿಯಮ್ ಮಟ್ಟವು ಸಾಮಾನ್ಯಕ್ಕಿಂತ ಹೆಚ್ಚಾಗಿರುವುದು.",
            "purpose": "ಹೆಚ್ಚಿನ ಪೊಟ್ಯಾಸಿಯಮ್ ಮಟ್ಟವನ್ನು ವಿವರಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "रक्त में पोटेशियम का स्तर सामान्य से अधिक होना।",
            "purpose": "उच्च सीरम पोटेशियम का वर्णन करता है।"
        }
    },
    {
        "term": "Hypokalaemia",
        "aliases": ["Hypokalemia"],
        "abbreviation": None,
        "full_form": "Hypokalaemia",
        "category": "Clinical Terminology",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "hy-poh-kuh-lee-mee-uh",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Blood potassium level is lower than the expected reference range.",
            "purpose": "Describes low serum potassium."
        },
        "kn": {
            "meaning": "ರಕ್ತದಲ್ಲಿ ಪೊಟ್ಯಾಸಿಯಮ್ ಮಟ್ಟವು ಸಾಮಾನ್ಯಕ್ಕಿಂತ ಕಡಿಮೆಯಾಗಿರುವುದು.",
            "purpose": "ಕಡಿಮೆ ಪೊಟ್ಯಾಸಿಯಮ್ ಮಟ್ಟವನ್ನು ವಿವರಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "रक्त में पोटेशियम का स्तर सामान्य से कम होना।",
            "purpose": "कम सीरम पोटेशियम को दर्शाता है।"
        }
    },
    {
        "term": "Hypertriglyceridaemia",
        "aliases": ["Hypertriglyceridemia"],
        "abbreviation": None,
        "full_form": "Hypertriglyceridaemia",
        "category": "Clinical Terminology",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "hy-per-try-glis-er-ih-dee-mee-uh",
        "source": "NHLBI (NIH)",
        "en": {
            "meaning": "Elevated triglyceride fat levels in the blood.",
            "purpose": "Summary term for above-range triglycerides."
        },
        "kn": {
            "meaning": "ರಕ್ತದಲ್ಲಿ ಟ್ರೈಗ್ಲಿಸರೈಡ್ ಕೊಬ್ಬಿನ ಮಟ್ಟ ಹೆಚ್ಚಾಗಿರುವುದು.",
            "purpose": "ಹೆಚ್ಚಿನ ಟ್ರೈಗ್ಲಿಸರೈಡ್ ಮಟ್ಟವನ್ನು ಸೂಚಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "रक्त में ट्राइग्लिसराइड वसा का स्तर बढ़ा होना।",
            "purpose": "उच्च ट्राइग्लिसराइड परिणामों के लिए सारांश शब्द।"
        }
    },
    {
        "term": "Acute vs Chronic",
        "aliases": ["Acute", "Chronic"],
        "abbreviation": None,
        "full_form": "Acute / Chronic",
        "category": "Report Structure",
        "body_system": "General",
        "pronunciation": "uh-kyoot / kron-ik",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "'Acute' means recent or sudden onset; 'chronic' means long-standing or developing gradually over time.",
            "purpose": "Timeframe adjectives widely used in radiology and discharge summaries."
        },
        "kn": {
            "meaning": "'ಅಕ್ಯೂಟ್' ಎಂದರೆ ಇತ್ತೀಚಿನ ಅಥವಾ ಹಠಾತ್ ಆರಂಭವಾದದ್ದು; 'ಕ್ರೋನಿಕ್' ಎಂದರೆ ದೀರ್ಘಕಾಲದಿಂದ ಇರುವುದು.",
            "purpose": "ಸಮಯದ ಅವಧಿಯನ್ನು ಸೂಚಿಸುವ ವೈದ್ಯಕೀಯ ಪದಗಳು."
        },
        "hi": {
            "meaning": "'एक्यूट' का अर्थ हाल ही में या अचानक शुरू हुआ; 'क्रोनिक' का अर्थ लंबे समय से चला आ रहा है।",
            "purpose": "रिपोर्ट में समयावधि बताने वाले शब्द।"
        }
    },
    {
        "term": "Differential Diagnosis",
        "aliases": ["DDx", "Clinical Correlation Advised"],
        "abbreviation": "DDx",
        "full_form": "Differential Diagnosis / Clinical Correlation",
        "category": "Report Structure",
        "body_system": "General",
        "pronunciation": "dif-er-en-shul",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A list of possible explanations that a doctor narrows down by combining symptoms, exam findings, and test results.",
            "purpose": "Explains why imaging reports often say 'clinical correlation advised'."
        },
        "kn": {
            "meaning": "ರೋಗಲಕ್ಷಣಗಳು ಮತ್ತು ಪರೀಕ್ಷಾ ವರದಿಗಳನ್ನು ಸೇರಿಸಿ ವೈದ್ಯರು ಪರಿಗಣಿಸುವ ಸಂಭವನೀಯ ಕಾರಣಗಳು.",
            "purpose": "ವರದಿಯಲ್ಲಿ 'ಕ್ಲಿನಿಕಲ್ ಕಾರಿಲೇಶನ್' ಏಕೆ ಬರೆಯಲಾಗುತ್ತದೆ ಎಂದು ತಿಳಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "संभावित कारणों की सूची जिसे डॉक्टर लक्षणों और जांच परिणामों को मिलाकर स्पष्ट करते हैं।",
            "purpose": "यह समझाता है कि रिपोर्ट में 'क्लिनिकल कोरिलेशन' क्यों लिखा जाता है।"
        }
    },
    {
        "term": "Pancytopenia",
        "aliases": [],
        "abbreviation": None,
        "full_form": "Pancytopenia",
        "category": "Clinical Terminology",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "pan-sy-toh-pee-nee-uh",
        "source": "NHLBI (NIH)",
        "en": {
            "meaning": "Lower-than-expected counts across all three major blood cell lines: red cells, white cells, and platelets.",
            "purpose": "Important CBC pattern requiring prompt clinician evaluation."
        },
        "kn": {
            "meaning": "ಕೆಂಪು ರಕ್ತ ಕಣಗಳು, ಬಿಳಿ ರಕ್ತ ಕಣಗಳು ಮತ್ತು ಪ್ಲೇಟ್‌ಲೆಟ್‌ಗಳು ಮೂರರ ಸಂಖ್ಯೆಯೂ ಕಡಿಮೆಯಾಗಿರುವ ಸ್ಥಿತಿ.",
            "purpose": "ಸಂಪೂರ್ಣ ರಕ್ತ ಪರೀಕ್ಷೆಯಲ್ಲಿ ಗಮನಿಸಬೇಕಾದ ಪ್ರಮುಖ ಅಂಶ."
        },
        "hi": {
            "meaning": "तीनों प्रमुख रक्त कोशिकाओं (लाल कोशिकाएं, श्वेत कोशिकाएं और प्लेटलेट्स) की संख्या अपेक्षा से कम होना।",
            "purpose": "महत्वपूर्ण सीबीसी पैटर्न जिसके लिए चिकित्सक की सलाह आवश्यक होती है।"
        }
    },
    {
        "term": "Absolute Neutrophil Count",
        "aliases": ["ANC"],
        "abbreviation": "ANC",
        "full_form": "Absolute Neutrophil Count",
        "category": "Complete Blood Count",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "ay-en-see",
        "source": "NCI (NIH)",
        "en": {
            "meaning": "The actual number of neutrophil white blood cells in the blood (rather than just a percentage).",
            "purpose": "Measures readiness to fight bacterial infections."
        },
        "kn": {
            "meaning": "ರಕ್ತದಲ್ಲಿರುವ ನ್ಯೂಟ್ರೋಫಿಲ್ ಬಿಳಿ ರಕ್ತ ಕಣಗಳ ನಿಜವಾದ ಒಟ್ಟು ಸಂಖ್ಯೆ.",
            "purpose": "ಬ್ಯಾಕ್ಟೀರಿಯಾ ಸೋಂಕಿನ ವಿರುದ್ಧ ಹೋರಾಡುವ ಸಾಮರ್ಥ್ಯವನ್ನು ಅಳೆಯಲು."
        },
        "hi": {
            "meaning": "रक्त में न्यूट्रोफिल श्वेत रक्त कोशिकाओं की वास्तविक संख्या।",
            "purpose": "जीवाणु संक्रमण से लड़ने की क्षमता को मापता है।"
        }
    },
    {
        "term": "Absolute Lymphocyte Count",
        "aliases": ["ALC"],
        "abbreviation": "ALC",
        "full_form": "Absolute Lymphocyte Count",
        "category": "Complete Blood Count",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "ay-el-see",
        "source": "NCI (NIH)",
        "en": {
            "meaning": "The actual number of lymphocyte white blood cells in a volume of blood.",
            "purpose": "Evaluates cellular and viral immune response."
        },
        "kn": {
            "meaning": "ರಕ್ತದಲ್ಲಿರುವ ಲಿಂಫೋಸೈಟ್ ಬಿಳಿ ರಕ್ತ ಕಣಗಳ ನಿಜವಾದ ಸಂಖ್ಯೆ.",
            "purpose": "ರೋಗನಿರೋಧಕ ಕಣಗಳ ಮಟ್ಟವನ್ನು ಅಳೆಯಲು."
        },
        "hi": {
            "meaning": "रक्त की एक मात्रा में लिम्फोसाइट श्वेत रक्त कोशिकाओं की वास्तविक संख्या।",
            "purpose": "प्रतिरक्षा प्रतिक्रिया का मूल्यांकन करता है।"
        }
    },
    {
        "term": "Absolute Eosinophil Count",
        "aliases": ["AEC"],
        "abbreviation": "AEC",
        "full_form": "Absolute Eosinophil Count",
        "category": "Complete Blood Count",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "ay-ee-see",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "The actual count of eosinophil white blood cells in the blood.",
            "purpose": "Often ordered to investigate allergies, asthma, or eosinophilia."
        },
        "kn": {
            "meaning": "ರಕ್ತದಲ್ಲಿರುವ ಇಯೊಸಿನೋಫಿಲ್ ಕಣಗಳ ನಿಜವಾದ ಸಂಖ್ಯೆ.",
            "purpose": "ಅಲರ್ಜಿ ಅಥವಾ ಅಸ್ತಮಾ ಕಾರಣಗಳನ್ನು ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "रक्त में इओसिनोफिल श्वेत रक्त कोशिकाओं की वास्तविक गिनती।",
            "purpose": "एलर्जी या अस्थमा की जांच के लिए अक्सर किया जाता है।"
        }
    },
    {
        "term": "Urine Ketone Bodies",
        "aliases": ["Acetone in Urine"],
        "abbreviation": "KET",
        "full_form": "Urine Ketone Bodies",
        "category": "Urine Examination",
        "body_system": "Endocrine & Metabolic",
        "pronunciation": "kee-tohn bod-eez",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Acidic byproducts of fat breakdown detected in urine.",
            "purpose": "Helps monitor metabolic balance in fasting or diabetes."
        },
        "kn": {
            "meaning": "ಕೊಬ್ಬು ವಿಭಜನೆಯಾದಾಗ ಮೂತ್ರದಲ್ಲಿ ಕಂಡುಬರುವ ಕೀಟೋನ್ ಅಂಶಗಳು.",
            "purpose": "ಮಧುಮೇಹ ಮತ್ತು ಚಯಾಪಚಯ ಸಮತೋಲನವನ್ನು ಪರೀಕ್ಷಿಸಲು."
        },
        "hi": {
            "meaning": "मूत्र में पाए जाने वाले वसा के टूटने के उप-उत्पाद।",
            "purpose": "उपवास या मधुमेह में चयापचय संतुलन की निगरानी में मदद करता है।"
        }
    },
    {
        "term": "Urine Nitrites",
        "aliases": ["Nitrite (Urine)"],
        "abbreviation": "NIT",
        "full_form": "Urine Nitrites",
        "category": "Urine Examination",
        "body_system": "Kidneys & Urinary System",
        "pronunciation": "ny-tryts",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A chemical clue in urine that certain bacteria can produce.",
            "purpose": "Part of rapid urine dipstick screening for urinary tract infection."
        },
        "kn": {
            "meaning": "ಕೆಲವು ಬ್ಯಾಕ್ಟೀರಿಯಾಗಳು ಮೂತ್ರದಲ್ಲಿ ಉತ್ಪಾದಿಸಬಹುದಾದ ರಾಸಾಯನಿಕ ಸೂಚನೆ.",
            "purpose": "ಮೂತ್ರನಾಳದ ಸೋಂಕಿನ ಪ್ರಾಥಮಿಕ ಪರೀಕ್ಷೆಯ ಭಾಗವಾಗಿದೆ."
        },
        "hi": {
            "meaning": "मूत्र में एक रासायनिक संकेत जो कुछ बैक्टीरिया द्वारा उत्पन्न हो सकता है।",
            "purpose": "मूत्र पथ के संक्रमण की प्रारंभिक जांच का हिस्सा।"
        }
    },
    {
        "term": "Leukocyte Esterase",
        "aliases": ["Urine Leukocyte Esterase"],
        "abbreviation": "LE",
        "full_form": "Leukocyte Esterase",
        "category": "Urine Examination",
        "body_system": "Kidneys & Urinary System",
        "pronunciation": "loo-koh-syte es-ter-ayz",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "An enzyme released by white blood cells in urine.",
            "purpose": "Screens for white blood cells suggesting urinary tract inflammation."
        },
        "kn": {
            "meaning": "ಮೂತ್ರದಲ್ಲಿರುವ ಬಿಳಿ ರಕ್ತ ಕಣಗಳಿಂದ ಬಿಡುಗಡೆಯಾಗುವ ಕಿಣ್ವ.",
            "purpose": "ಮೂತ್ರನಾಳದ ಉರಿಯೂತವನ್ನು ಪತ್ತೆಹಚ್ಚಲು."
        },
        "hi": {
            "meaning": "मूत्र में श्वेत रक्त कोशिकाओं द्वारा छोड़ा जाने वाला एक एंजाइम।",
            "purpose": "मूत्र पथ में सूजन का संकेत देने वाली जांच।"
        }
    },
    {
        "term": "Procalcitonin",
        "aliases": ["PCT"],
        "abbreviation": "PCT",
        "full_form": "Procalcitonin",
        "category": "Inflammation",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "proh-kal-sih-toh-nin",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A blood biomarker that rises more strongly during systemic bacterial infections than viral ones.",
            "purpose": "Helps clinicians assess infection severity."
        },
        "kn": {
            "meaning": "ಬ್ಯಾಕ್ಟೀರಿಯಾ ಸೋಂಕುಗಳ ಸಮಯದಲ್ಲಿ ರಕ್ತದಲ್ಲಿ ಹೆಚ್ಚಾಗುವ ಜೈವಿಕ ಸೂಚಕ.",
            "purpose": "ಸೋಂಕಿನ ತೀವ್ರತೆಯನ್ನು ಅಳೆಯಲು ವೈದ್ಯರಿಗೆ ಸಹಾಯ ಮಾಡುತ್ತದೆ."
        },
        "hi": {
            "meaning": "एक रक्त बायोमार्कर जो वायरल संक्रमण की तुलना में बैक्टीरियल संक्रमण में अधिक बढ़ता है।",
            "purpose": "संक्रमण की गंभीरता का आकलन करने में मदद करता है।"
        }
    },
    {
        "term": "Widal Test",
        "aliases": ["Typhoid Widal"],
        "abbreviation": None,
        "full_form": "Widal Agglutination Test",
        "category": "Microbiology",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "vy-dahl test",
        "source": "WHO / Clinical Microbiology",
        "en": {
            "meaning": "A blood antibody test historically used to check for exposure to Salmonella typhi bacteria.",
            "purpose": "Interpreted carefully with fever history and blood cultures."
        },
        "kn": {
            "meaning": "ಟೈಫಾಯಿಡ್ ಜ್ವರಕ್ಕೆ ಕಾರಣವಾಗುವ ಬ್ಯಾಕ್ಟೀರಿಯಾದ ಪ್ರತಿಕಾಯಗಳನ್ನು ಪರೀಕ್ಷಿಸುವ ರಕ್ತ ಪರೀಕ್ಷೆ.",
            "purpose": "ಜ್ವರದ ಇತಿಹಾಸ ಮತ್ತು ಇತರ ಪರೀಕ್ಷೆಗಳೊಂದಿಗೆ ವಿಶ್ಲೇಷಿಸಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "साल्मोनेला टाइफी बैक्टीरिया के प्रति एंटीबॉडी की जांच करने वाला एक रक्त परीक्षण।",
            "purpose": "बुखार के इतिहास और अन्य जांचों के साथ सावधानी से देखा जाता है।"
        }
    },
    {
        "term": "NS1 Antigen / Dengue Serology",
        "aliases": ["Dengue NS1", "Dengue IgM", "Dengue IgG"],
        "abbreviation": "NS1",
        "full_form": "Dengue Non-Structural Protein 1 Antigen",
        "category": "Microbiology",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "en-es-wun",
        "source": "WHO",
        "en": {
            "meaning": "Detects a viral protein or antibodies linked to dengue virus infection.",
            "purpose": "Checked during acute fever evaluation alongside platelet counts."
        },
        "kn": {
            "meaning": "ಡೆಂಗ್ಯೂ ವೈರಸ್ ಪ್ರೋಟೀನ್ ಅಥವಾ ಪ್ರತಿಕಾಯಗಳನ್ನು ಪತ್ತೆಹಚ್ಚುವ ಪರೀಕ್ಷೆ.",
            "purpose": "ಜ್ವರ ಮತ್ತು ಪ್ಲೇಟ್‌ಲೆಟ್ ಕಡಿಮೆಯಾದಾಗ ಪರೀಕ್ಷಿಸಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "डेंगू वायरस संक्रमण से जुड़े वायरल प्रोटीन या एंटीबॉडी का पता लगाता है।",
            "purpose": "तेज बुखार और प्लेटलेट जांच के साथ किया जाता है।"
        }
    },
    {
        "term": "HBsAg",
        "aliases": ["Hepatitis B Surface Antigen"],
        "abbreviation": "HBsAg",
        "full_form": "Hepatitis B Surface Antigen",
        "category": "Microbiology",
        "body_system": "Liver & Digestive System",
        "pronunciation": "aych-bee-es-ay-jee",
        "source": "CDC / MedlinePlus",
        "en": {
            "meaning": "A screening marker for Hepatitis B virus protein in the blood; 'Non-Reactive' or 'Negative' means not detected.",
            "purpose": "Routine viral screening before procedures or during liver workups."
        },
        "kn": {
            "meaning": "ರಕ್ತದಲ್ಲಿ ಹೆಪಟೈಟಿಸ್ ಬಿ ವೈರಸ್ ಪ್ರೋಟೀನ್ ಇದೆಯೇ ಎಂದು ನೋಡುವ ಪರೀಕ್ಷೆ; 'ನಾನ್-ರಿಯಾಕ್ಟಿವ್' ಎಂದರೆ ಪತ್ತೆಯಾಗಿಲ್ಲ ಎಂದರ್ಥ.",
            "purpose": "ಸಾಮಾನ್ಯ ವೈರಲ್ ಸ್ಕ್ರೀನಿಂಗ್ ಪರೀಕ್ಷೆ."
        },
        "hi": {
            "meaning": "रक्त में हेपेटाइटिस बी वायरस प्रोटीन की जांच; 'नॉन-रिएक्टिव' या 'नेगेटिव' का अर्थ है कि यह नहीं पाया गया।",
            "purpose": "नियमित वायरल स्क्रीनिंग परीक्षण।"
        }
    },
    {
        "term": "Chest X-Ray PA View",
        "aliases": ["CXR PA", "Chest Radiograph"],
        "abbreviation": "CXR PA",
        "full_form": "Chest X-Ray Posteroanterior View",
        "category": "Radiology & Imaging",
        "body_system": "Lungs & Respiratory System",
        "pronunciation": "chest eks-ray pee-ay",
        "source": "RadiologyInfo / RSNA",
        "en": {
            "meaning": "Standard chest X-ray taken with the beam passing from back to front while standing.",
            "purpose": "Visualizes the lungs, heart silhouette, ribs, and diaphragm."
        },
        "kn": {
            "meaning": "ನಿಂತಿರುವಾಗ ಹಿಂಭಾಗದಿಂದ ಮುಂಭಾಗಕ್ಕೆ ತೆಗೆಯುವ ಪ್ರಮಾಣಿತ ಎದೆಯ ಎಕ್ಸ್-ರೇ.",
            "purpose": "ಶ್ವಾಸಕೋಶ, ಹೃದಯದ ಆಕಾರ ಮತ್ತು ಪಕ್ಕೆಲುಬುಗಳನ್ನು ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "खड़े होकर पीछे से आगे की ओर लिया जाने वाला मानक चेस्ट एक्स-रे।",
            "purpose": "फेफड़ों, हृदय के आकार और पसलियों को देखने के लिए।"
        }
    },
    {
        "term": "MRI (Magnetic Resonance Imaging)",
        "aliases": ["MRI", "T1 Weighted", "T2 Weighted", "FLAIR"],
        "abbreviation": "MRI",
        "full_form": "Magnetic Resonance Imaging",
        "category": "Radiology & Imaging",
        "body_system": "Brain & Nervous System",
        "pronunciation": "em-ar-eye",
        "source": "NIBIB (NIH)",
        "en": {
            "meaning": "An imaging scan using strong magnets and radio waves (without X-ray radiation) to show soft tissues in high detail.",
            "purpose": "Detailed evaluation of brain, spine, joints, and organs."
        },
        "kn": {
            "meaning": "ಎಕ್ಸ್-ರೇ ವಿಕಿರಣವಿಲ್ಲದೆ ಆಯಸ್ಕಾಂತ ಮತ್ತು ರೇಡಿಯೋ ತರಂಗಗಳನ್ನು ಬಳಸಿ ಮೃದು ಅಂಗಾಂಶಗಳನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ತೋರಿಸುವ ಸ್ಕ್ಯಾನ್.",
            "purpose": "ಮೆದುಳು, ಬೆನ್ನುಮೂಳೆ ಮತ್ತು ಕೀಲುಗಳ ವಿವರವಾದ ಪರೀಕ್ಷೆಗೆ."
        },
        "hi": {
            "meaning": "एक्स-रे विकिरण के बिना मजबूत चुंबक और रेडियो तरंगों का उपयोग करके कोमल ऊतकों की विस्तृत तस्वीर लेने वाला स्कैन।",
            "purpose": "मस्तिष्क, रीढ़ और जोड़ों के विस्तृत मूल्यांकन के लिए।"
        }
    },
    {
        "term": "CT Scan (Computed Tomography)",
        "aliases": ["CT", "CECT", "NCCT", "HRCT"],
        "abbreviation": "CT",
        "full_form": "Computed Tomography Scan",
        "category": "Radiology & Imaging",
        "body_system": "General",
        "pronunciation": "see-tee skan",
        "source": "NIBIB (NIH)",
        "en": {
            "meaning": "A specialized X-ray scan that combines multiple cross-sectional slices into detailed 3D views of internal structures.",
            "purpose": "Evaluates chest, abdomen, head, bones, and blood vessels rapidly."
        },
        "kn": {
            "meaning": "ದೇಹದ ಒಳಭಾಗದ ಅಡ್ಡ-ವಿಭಾಗದ ಚಿತ್ರಗಳನ್ನು ತೆಗೆದು ಸ್ಪಷ್ಟ ಮಾಹಿತಿ ನೀಡುವ ವಿಶೇಷ ಎಕ್ಸ್-ರೇ ಸ್ಕ್ಯಾನ್.",
            "purpose": "ಎದೆ, ಹೊಟ್ಟೆ, ತಲೆ ಮತ್ತು ಮೂಳೆಗಳ ತ್ವರಿತ ಪರೀಕ್ಷೆಗೆ."
        },
        "hi": {
            "meaning": "एक विशेष एक्स-रे स्कैन जो आंतरिक अंगों की विस्तृत क्रॉस-सेक्शनल तस्वीरें बनाता है।",
            "purpose": "छाती, पेट, सिर और हड्डियों के त्वरित मूल्यांकन के लिए।"
        }
    },
    {
        "term": "Ultrasonography (USG)",
        "aliases": ["USG", "Ultrasound", "Sonography"],
        "abbreviation": "USG",
        "full_form": "Ultrasonography",
        "category": "Radiology & Imaging",
        "body_system": "General",
        "pronunciation": "ul-truh-suh-nog-ruh-fee",
        "source": "NIBIB (NIH)",
        "en": {
            "meaning": "A radiation-free scan that uses high-frequency sound waves to create images of internal organs.",
            "purpose": "Commonly examines liver, gallbladder, kidneys, thyroid, and pelvis."
        },
        "kn": {
            "meaning": "ವಿಕಿರಣವಿಲ್ಲದೆ ಶಬ್ದ ತರಂಗಗಳನ್ನು ಬಳಸಿ ದೇಹದ ಒಳಗಿನ ಅಂಗಗಳ ಚಿತ್ರವನ್ನು ತೋರಿಸುವ ಸ್ಕ್ಯಾನ್.",
            "purpose": "ಯಕೃತ್ತು, ಪಿತ್ತಕೋಶ, ಮೂತ್ರಪಿಂಡ ಮತ್ತು ಥೈರಾಯ್ಡ್ ಪರೀಕ್ಷೆಗೆ."
        },
        "hi": {
            "meaning": "विकिरण-मुक्त स्कैन जो आंतरिक अंगों की छवियां बनाने के लिए ध्वनि तरंगों का उपयोग करता है।",
            "purpose": "लिवर, पित्ताशय, गुर्दे और थायरॉयड की जांच के लिए।"
        }
    },
    {
        "term": "Discharge Summary",
        "aliases": ["Hospital Discharge Summary"],
        "abbreviation": None,
        "full_form": "Hospital Discharge Summary",
        "category": "Report Structure",
        "body_system": "General",
        "pronunciation": "dis-charj sum-er-ee",
        "source": "NHS / Joint Commission",
        "en": {
            "meaning": "A clinical summary prepared when leaving a hospital, listing admission reason, procedures, key results, and follow-up instructions.",
            "purpose": "Helps patients and follow-up doctors continue care safely."
        },
        "kn": {
            "meaning": "ಆಸ್ಪತ್ರೆಯಿಂದ ಬಿಡುಗಡೆಯಾಗುವಾಗ ನೀಡಲಾಗುವ ಸಂಪೂರ್ಣ ಚಿಕಿತ್ಸಾ ವಿವರ ಮತ್ತು ಮುಂದಿನ ಸೂಚನೆಗಳ ವರದಿ.",
            "purpose": "ಮುಂದಿನ ಚಿಕಿತ್ಸೆ ಮತ್ತು ಫಾಲೋ-ಅಪ್‌ಗೆ ಸಹಾಯ ಮಾಡುತ್ತದೆ."
        },
        "hi": {
            "meaning": "अस्पताल से छुट्टी के समय तैयार किया गया सारांश, जिसमें भर्ती का कारण, मुख्य परिणाम और आगे के निर्देश होते हैं।",
            "purpose": "आगे की देखभाल को सुरक्षित रूप से जारी रखने में मदद करता है।"
        }
    },
    {
        "term": "Reference Range",
        "aliases": ["Biological Reference Interval", "Normal Range"],
        "abbreviation": "Ref. Range",
        "full_form": "Biological Reference Interval",
        "category": "Report Structure",
        "body_system": "General",
        "pronunciation": "ref-er-ens raynj",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "The range of values typically seen in about 95% of healthy people tested using that specific lab method.",
            "purpose": "Provides context for interpreting a lab result; slightly outside values are not automatically a disease."
        },
        "kn": {
            "meaning": "ಆ ನಿರ್ದಿಷ್ಟ ಲ್ಯಾಬ್ ವಿಧಾನದಲ್ಲಿ ಆರೋಗ್ಯವಂತ ಜನರಲ್ಲಿ ಸಾಮಾನ್ಯವಾಗಿ ಕಂಡುಬರುವ ಮೌಲ್ಯಗಳ ವ್ಯಾಪ್ತಿ.",
            "purpose": "ಪರೀಕ್ಷಾ ಫಲಿತಾಂಶಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳಲು ಮಾರ್ಗದರ್ಶಿ."
        },
        "hi": {
            "meaning": "उस विशिष्ट लैब पद्धति में स्वस्थ लोगों में आमतौर पर देखे जाने वाले मानों की सीमा।",
            "purpose": "लैब परिणाम की व्याख्या करने के लिए संदर्भ प्रदान करता है।"
        }
    },
    {
        "term": "A/C / Fasting",
        "aliases": ["Fasting", "Empty Stomach"],
        "abbreviation": None,
        "full_form": "Fasting State",
        "category": "Report Structure",
        "body_system": "General",
        "pronunciation": "fast-ing",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A blood draw performed after avoiding food and caloric drinks for 8–12 hours (plain water is usually allowed).",
            "purpose": "Ensures accurate glucose and triglyceride measurements."
        },
        "kn": {
            "meaning": "8–12 ಗಂಟೆಗಳ ಕಾಲ ಆಹಾರ ಸೇವಿಸದೆ (ನೀರು ಕುಡಿಯಬಹುದು) ಮಾಡಲಾಗುವ ರಕ್ತ ಪರೀಕ್ಷೆ.",
            "purpose": "ರಕ್ತದ ಸಕ್ಕರೆ ಮತ್ತು ಕೊಬ್ಬಿನ ನಿಖರ ಅಳತೆಗಾಗಿ."
        },
        "hi": {
            "meaning": "8–12 घंटे तक भोजन और कैलोरी वाले पेय से परहेज के बाद किया गया रक्त परीक्षण।",
            "purpose": "ग्लूकोज और ट्राइग्लिसराइड की सटीक माप सुनिश्चित करता है।"
        }
    },
    {
        "term": "Haemolysis",
        "aliases": ["Hemolysis", "Haemolysed Sample"],
        "abbreviation": None,
        "full_form": "Sample Haemolysis",
        "category": "Report Structure",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "hee-mol-ih-sis",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Breaking open of red blood cells in the blood tube, which can falsely raise lab potassium or AST readings.",
            "purpose": "Lab quality note explaining why a repeat sample is sometimes requested."
        },
        "kn": {
            "meaning": "ಪರೀಕ್ಷಾ ಟ್ಯೂಬ್‌ನಲ್ಲಿ ಕೆಂಪು ರಕ್ತ ಕಣಗಳು ಒಡೆಯುವುದು; ಇದು ಕೆಲವು ಪರೀಕ್ಷಾ ಮೌಲ್ಯಗಳ ಮೇಲೆ ಪರಿಣಾಮ ಬೀರಬಹುದು.",
            "purpose": "ಲ್ಯಾಬ್ ಮಾದರಿಯ ಗುಣಮಟ್ಟದ ಟಿಪ್ಪಣಿ."
        },
        "hi": {
            "meaning": "ब्लड ट्यूब में लाल रक्त कोशिकाओं का टूटना, जिससे पोटेशियम या AST रीडिंग प्रभावित हो सकती है।",
            "purpose": "लैब गुणवत्ता नोट जो बताता है कि कभी-कभी दोबारा सैंपल क्यों मांगा जाता है।"
        }
    },
    {
        "term": "Lipemic Sample",
        "aliases": ["Lipaemia", "Lipemia"],
        "abbreviation": None,
        "full_form": "Lipemic Serum Sample",
        "category": "Report Structure",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "ly-pee-mik",
        "source": "Clinical Chemistry Reference",
        "en": {
            "meaning": "Cloudy or milky appearance of blood serum due to high triglycerides or a recent fatty meal.",
            "purpose": "Lab sample quality note."
        },
        "kn": {
            "meaning": "ಹೆಚ್ಚಿನ ಕೊಬ್ಬಿನಂಶದಿಂದ ರಕ್ತದ ಸೀರಮ್ ಮಸುಕಾಗಿ ಕಾಣಿಸುವುದು.",
            "purpose": "ಲ್ಯಾಬ್ ಮಾದರಿಯ ಗುಣಮಟ್ಟದ ಟಿಪ್ಪಣಿ."
        },
        "hi": {
            "meaning": "उच्च ट्राइग्लिसराइड्स या हाल ही के वसायुक्त भोजन के कारण रक्त सीरम का धुंधला दिखना।",
            "purpose": "लैब नमूना गुणवत्ता नोट।"
        }
    },
    {
        "term": "Icteric Sample",
        "aliases": ["Icterus"],
        "abbreviation": None,
        "full_form": "Icteric Serum Sample",
        "category": "Report Structure",
        "body_system": "Liver & Digestive System",
        "pronunciation": "ik-ter-ik",
        "source": "Clinical Chemistry Reference",
        "en": {
            "meaning": "Deep yellow colour of the blood serum caused by elevated bilirubin.",
            "purpose": "Lab visual observation matching elevated bilirubin levels."
        },
        "kn": {
            "meaning": "ಹೆಚ್ಚಿನ ಬಿಲಿರುಬಿನ್ ಕಾರಣದಿಂದ ರಕ್ತದ ಸೀರಮ್ ಗಾಢ ಹಳದಿ ಬಣ್ಣದಲ್ಲಿರುವುದು.",
            "purpose": "ಹೆಚ್ಚಿನ ಬಿಲಿರುಬಿನ್‌ಗೆ ಸಂಬಂಧಿಸಿದ ಲ್ಯಾಬ್ ವೀಕ್ಷಣೆ."
        },
        "hi": {
            "meaning": "बढ़े हुए बिलीरुबिन के कारण रक्त सीरम का गहरा पीला रंग।",
            "purpose": "उच्च बिलीरुबिन से मेल खाने वाला लैब अवलोकन।"
        }
    },
    {
        "term": "Reactive / Non-Reactive",
        "aliases": ["Non-Reactive", "Reactive"],
        "abbreviation": None,
        "full_form": "Serology Reactivity Status",
        "category": "Report Structure",
        "body_system": "General",
        "pronunciation": "ree-ak-tiv",
        "source": "CDC / MedlinePlus",
        "en": {
            "meaning": "'Non-reactive' means the test did not detect the target marker (negative); 'reactive' means a signal was detected and may require confirmation.",
            "purpose": "Qualitative screening terminology."
        },
        "kn": {
            "meaning": "'ನಾನ್-ರಿಯಾಕ್ಟಿವ್' ಎಂದರೆ ಪರೀಕ್ಷಿಸಿದ ಅಂಶ ಪತ್ತೆಯಾಗಿಲ್ಲ (ನೆಗೆಟಿವ್); 'ರಿಯಾಕ್ಟಿವ್' ಎಂದರೆ ಪ್ರತಿಕ್ರಿಯೆ ಕಂಡುಬಂದಿದೆ.",
            "purpose": "ಗುಣಾತ್ಮಕ ಸ್ಕ್ರೀನಿಂಗ್ ಪರೀಕ್ಷೆಗಳ ಫಲಿತಾಂಶ ಪದ."
        },
        "hi": {
            "meaning": "'नॉन-रिएक्टिव' का अर्थ है कि लक्ष्य मार्कर नहीं मिला (नेगेटिव); 'रिएक्टिव' का अर्थ है संकेत मिला है।",
            "purpose": "गुणात्मक स्क्रीनिंग शब्दावली।"
        }
    },
    {
        "term": "Atypical Lymphocytes",
        "aliases": ["Reactive Lymphocytes"],
        "abbreviation": None,
        "full_form": "Reactive / Atypical Lymphocytes",
        "category": "Complete Blood Count",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "ay-tip-ih-kul lim-fuh-syts",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "White blood cells that appear larger because they are actively responding to a viral infection or immune trigger.",
            "purpose": "Smear note showing active immune stimulation."
        },
        "kn": {
            "meaning": "ವೈರಸ್ ಸೋಂಕಿಗೆ ಪ್ರತಿಕ್ರಿಯಿಸುತ್ತಿರುವುದರಿಂದ ದೊಡ್ಡದಾಗಿ ಕಾಣಿಸುವ ಬಿಳಿ ರಕ್ತ ಕಣಗಳು.",
            "purpose": "ರೋಗನಿರೋಧಕ ಸಕ್ರಿಯತೆಯನ್ನು ತೋರಿಸುವ ಸ್ಮೀಯರ್ ಟಿಪ್ಪಣಿ."
        },
        "hi": {
            "meaning": "श्वेत रक्त कोशिकाएं जो वायरल संक्रमण या प्रतिरक्षा ट्रिगर के प्रति प्रतिक्रिया करते समय बड़ी दिखाई देती हैं।",
            "purpose": "सक्रिय प्रतिरक्षा प्रतिक्रिया दिखाने वाला स्मीयर नोट।"
        }
    },
    {
        "term": "Band Cells (Bands)",
        "aliases": ["Stab Cells", "Left Shift"],
        "abbreviation": None,
        "full_form": "Band Neutrophils",
        "category": "Complete Blood Count",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "band sels",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Slightly immature neutrophils released quickly by bone marrow when fighting acute infection or inflammation.",
            "purpose": "Evaluated in differential blood counts."
        },
        "kn": {
            "meaning": "ತೀವ್ರ ಸೋಂಕಿನ ವಿರುದ್ಧ ಹೋರಾಡಲು ಮೂಳೆ ಮಜ್ಜೆಯಿಂದ ತ್ವರಿತವಾಗಿ ಬಿಡುಗಡೆಯಾಗುವ ಎಳೆಯ ನ್ಯೂಟ್ರೋಫಿಲ್ ಕಣಗಳು.",
            "purpose": "ರಕ್ತದ ವಿಭಜಿತ ಎಣಿಕೆಯಲ್ಲಿ ಪರಿಶೀಲಿಸಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "तीव्र संक्रमण से लड़ने के लिए अस्थि मज्जा द्वारा तेजी से छोड़े गए थोड़ा अपरिपक्व न्यूट्रोफिल।",
            "purpose": "डिफरेंशियल ब्लड काउंट में जांचा जाता है।"
        }
    },
    {
        "term": "Lactate",
        "aliases": ["Serum Lactate", "Lactic Acid"],
        "abbreviation": "LAC",
        "full_form": "Serum Lactate",
        "category": "General Chemistry",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "lak-tayt",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A substance produced when cells make energy without enough oxygen or during strenuous exercise.",
            "purpose": "Monitors tissue oxygen delivery in hospital care."
        },
        "kn": {
            "meaning": "ಕಣಗಳಿಗೆ ಸಾಕಷ್ಟು ಆಮ್ಲಜನಕ ಸಿಗದಿದ್ದಾಗ ಅಥವಾ ತೀವ್ರ ವ್ಯಾಯಾಮದ ಸಮಯದಲ್ಲಿ ಉಂಟಾಗುವ ಪದಾರ್ಥ.",
            "purpose": "ಅಂಗಾಂಶಗಳಿಗೆ ಆಮ್ಲಜನಕ ಪೂರೈಕೆಯನ್ನು ಮೇಲ್ವಿಚಾರಣೆ ಮಾಡಲು."
        },
        "hi": {
            "meaning": "एक पदार्थ जो तब बनता है जब कोशिकाएं पर्याप्त ऑक्सीजन के बिना ऊर्जा बनाती हैं या कठिन व्यायाम के दौरान।",
            "purpose": "अस्पताल देखभाल में ऊतक ऑक्सीजन आपूर्ति की निगरानी करता है।"
        }
    },
    {
        "term": "Prostate Enlargement (BPH)",
        "aliases": ["BPH", "Benign Prostatic Hyperplasia"],
        "abbreviation": "BPH",
        "full_form": "Benign Prostatic Hyperplasia",
        "category": "Radiology & Imaging",
        "body_system": "Kidneys & Urinary System",
        "pronunciation": "bee-pee-aych",
        "source": "NIDDK (NIH)",
        "en": {
            "meaning": "Non-cancerous enlargement of the prostate gland common with aging, which can narrow the urine passage.",
            "purpose": "Common ultrasound impression explaining urinary symptoms."
        },
        "kn": {
            "meaning": "ವಯಸ್ಸಾದಂತೆ ಕಂಡುಬರುವ ಕ್ಯಾನ್ಸರ್ ಅಲ್ಲದ ಪ್ರೋಸ್ಟೇಟ್ ಗ್ರಂಥಿಯ ಬೆಳವಣಿಗೆ.",
            "purpose": "ಅಲ್ಟ್ರಾಸೌಂಡ್ ವರದಿಯಲ್ಲಿ ಪ್ರೋಸ್ಟೇಟ್ ಹಿಗ್ಗುವಿಕೆಯನ್ನು ವಿವರಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "उम्र के साथ होने वाली प्रोस्टेट ग्रंथि की गैर-कैंसरयुक्त वृद्धि।",
            "purpose": "मूत्र संबंधी लक्षणों को समझाने वाला सामान्य अल्ट्रासाउंड निष्कर्ष।"
        }
    },
    {
        "term": "Fibroid",
        "aliases": ["Uterine Fibroid", "Leiomyoma"],
        "abbreviation": None,
        "full_form": "Uterine Leiomyoma (Fibroid)",
        "category": "Radiology & Imaging",
        "body_system": "General",
        "pronunciation": "fy-broyd",
        "source": "NICHD (NIH)",
        "en": {
            "meaning": "A common, benign (non-cancerous) smooth muscle growth in or on the wall of the uterus.",
            "purpose": "Frequently noted on pelvic ultrasound or MRI."
        },
        "kn": {
            "meaning": "ಗರ್ಭಕೋಶದ ಗೋಡೆಯಲ್ಲಿ ಕಂಡುಬರುವ ಸಾಮಾನ್ಯ, ಕ್ಯಾನ್ಸರ್ ಅಲ್ಲದ ಸ್ನಾಯು ಗಂಟು.",
            "purpose": "ಪೆಲ್ವಿಕ್ ಅಲ್ಟ್ರಾಸೌಂಡ್ ವರದಿಯಲ್ಲಿ ವಿವರಿಸಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "गर्भाशय की दीवार में होने वाली एक सामान्य, गैर-कैंसरयुक्त मांसपेशी वृद्धि।",
            "purpose": "पेल्विक अल्ट्रासाउंड या एमआरआई में अक्सर देखा जाता है।"
        }
    },
    {
        "term": "Endometrial Thickness",
        "aliases": ["Endometrium"],
        "abbreviation": "ET",
        "full_form": "Endometrial Lining Thickness",
        "category": "Radiology & Imaging",
        "body_system": "General",
        "pronunciation": "en-doh-mee-tree-ul",
        "source": "RadiologyInfo / RSNA",
        "en": {
            "meaning": "The measured thickness of the inner lining of the uterus, which varies naturally with menstrual cycle phase and age.",
            "purpose": "Standard measurement on pelvic ultrasound."
        },
        "kn": {
            "meaning": "ಗರ್ಭಕೋಶದ ಒಳಪದರದ ದಪ್ಪ; ಇದು ವಯಸ್ಸು ಮತ್ತು ಋತುಚಕ್ರದ ಹಂತದೊಂದಿಗೆ ಬದಲಾಗುತ್ತದೆ.",
            "purpose": "ಪೆಲ್ವಿಕ್ ಅಲ್ಟ್ರಾಸೌಂಡ್‌ನಲ್ಲಿ ಪ್ರಮಾಣಿತ ಅಳತೆ."
        },
        "hi": {
            "meaning": "गर्भाशय की भीतरी परत की मापी गई मोटाई, जो मासिक धर्म के चरण और उम्र के अनुसार स्वाभाविक रूप से बदलती है।",
            "purpose": "पेल्विक अल्ट्रासाउंड पर मानक माप।"
        }
    },
    {
        "term": "Sinusitis",
        "aliases": ["Mucosal Thickening", "Maxillary Sinusitis"],
        "abbreviation": None,
        "full_form": "Paranasal Sinusitis / Mucosal Thickening",
        "category": "Radiology & Imaging",
        "body_system": "Brain & Nervous System",
        "pronunciation": "sy-nuh-sy-tis",
        "source": "NIAID (NIH)",
        "en": {
            "meaning": "Inflammation or fluid/lining thickening inside the air-filled sinus cavities around the nose and forehead.",
            "purpose": "Common incidental or primary finding on head CT or MRI."
        },
        "kn": {
            "meaning": "ಮೂಗು ಮತ್ತು ಹಣೆಯ ಸುತ್ತಲಿನ ಗಾಳಿಯ ಕುಳಿಗಳಲ್ಲಿ (ಸೈನಸ್) ಉರಿಯೂತ ಅಥವಾ ಪದರ ದಪ್ಪಗಾಗಿರುವುದು.",
            "purpose": "ತಲೆಯ ಸಿಟಿ ಅಥವಾ ಎಂಆರ್‌ಐ ವರದಿಯಲ್ಲಿ ಸಾಮಾನ್ಯವಾಗಿ ಕಾಣಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "नाक और माथे के आसपास हवा से भरी साइनस गुहाओं के अंदर सूजन या परत का मोटा होना।",
            "purpose": "सिर के सीटी या एमआरआई में सामान्य रूप से दिखने वाला निष्कर्ष।"
        }
    },
    {
        "term": "Spinal Cord Compression",
        "aliases": ["Cord Compression", "Thecal Sac Indentation"],
        "abbreviation": None,
        "full_form": "Spinal Cord / Thecal Sac Compression",
        "category": "Radiology & Imaging",
        "body_system": "Skeletal System",
        "pronunciation": "spy-nul kord kum-presh-un",
        "source": "NINDS (NIH)",
        "en": {
            "meaning": "Pressure on the spinal cord or its protective sac from a disc or bone spur. Reports often state 'no cord compression' when clear.",
            "purpose": "Crucial safety statement on spine MRI reports."
        },
        "kn": {
            "meaning": "ಬೆನ್ನುಹುರಿ ಅಥವಾ ಅದರ ರಕ್ಷಣಾತ್ಮಕ ಚೀಲದ ಮೇಲಿನ ಒತ್ತಡ. 'ನೋ ಕಾರ್ಡ್ ಕಂಪ್ರೆಶನ್' ಎಂದರೆ ಒತ್ತಡವಿಲ್ಲ ಎಂದರ್ಥ.",
            "purpose": "ಬೆನ್ನುಮೂಳೆಯ ಎಂಆರ್‌ಐ ವರದಿಯಲ್ಲಿನ ಪ್ರಮುಖ ಸುರಕ್ಷತಾ ಪರಿಶೀಲನೆ."
        },
        "hi": {
            "meaning": "डिस्क या हड्डी से रीढ़ की हड्डी पर दबाव। 'नो कॉर्ड कम्प्रेशन' का अर्थ है कि कोई दबाव नहीं है।",
            "purpose": "स्पाइन एमआरआई रिपोर्ट में महत्वपूर्ण सुरक्षा जांच।"
        }
    },
    {
        "term": "BMD / Osteopenia / Osteoporosis",
        "aliases": ["Osteopenia", "Osteoporosis", "DEXA T-score"],
        "abbreviation": "BMD",
        "full_form": "Bone Mineral Density",
        "category": "Radiology & Imaging",
        "body_system": "Skeletal System",
        "pronunciation": "os-tee-oh-pee-nee-uh",
        "source": "NIAMS (NIH)",
        "en": {
            "meaning": "Measures bone calcium mineral strength; osteopenia indicates mildly lower density, while osteoporosis indicates greater bone thinning.",
            "purpose": "Evaluates bone strength and fracture prevention needs."
        },
        "kn": {
            "meaning": "ಮೂಳೆಯ ಖನಿಜ ಸಾಂದ್ರತೆಯನ್ನು ಅಳೆಯುತ್ತದೆ; ಆಸ್ಟಿಯೋಪೀನಿಯಾ ಎಂದರೆ ಸ್ವಲ್ಪ ಕಡಿಮೆ ಸಾಂದ್ರತೆ.",
            "purpose": "ಮೂಳೆಯ ಬಲವನ್ನು ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "हड्डी के खनिज घनत्व को मापता है; ऑस्टियोपीनिया हल्का कम घनत्व और ऑस्टियोपोरोसिस अधिक कमजोरी दर्शाता है।",
            "purpose": "हड्डी की मजबूती का मूल्यांकन करने के लिए।"
        }
    },
    {
        "term": "Rheumatoid Factor",
        "aliases": ["RA Factor", "RF"],
        "abbreviation": "RF",
        "full_form": "Rheumatoid Factor",
        "category": "Autoimmune & Inflammation",
        "body_system": "Skeletal System",
        "pronunciation": "roo-muh-toyd fak-ter",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "An antibody sometimes found in the blood during autoimmune joint inflammation.",
            "purpose": "Reviewed alongside symptoms and other markers when evaluating joint pain."
        },
        "kn": {
            "meaning": "ಕೀಲುಗಳ ಉರಿಯೂತದ ಮೌಲ್ಯಮಾಪನದಲ್ಲಿ ಪರೀಕ್ಷಿಸಲಾಗುವ ಪ್ರತಿಕಾಯ.",
            "purpose": "ಕೀಲು ನೋವಿನ ಕಾರಣಗಳನ್ನು ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "एक एंटीबॉडी जो कभी-कभी ऑटोइम्यून जोड़ों की सूजन के दौरान रक्त में पाई जाती है।",
            "purpose": "जोड़ों के दर्द के मूल्यांकन में लक्षणों के साथ देखा जाता है।"
        }
    },
    {
        "term": "ASO Titre",
        "aliases": ["ASLO", "Anti-Streptolysin O"],
        "abbreviation": "ASO",
        "full_form": "Anti-Streptolysin O Titre",
        "category": "Autoimmune & Inflammation",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "ay-es-oh ty-ter",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Measures antibodies made after a recent streptococcal bacterial infection.",
            "purpose": "Helps check for recent strep throat or post-strep symptoms."
        },
        "kn": {
            "meaning": "ಇತ್ತೀಚಿನ ಸ್ಟ್ರೆಪ್ಟೋಕಾಕಲ್ ಬ್ಯಾಕ್ಟೀರಿಯಾ ಸೋಂಕಿನ ನಂತರ ಉಂಟಾಗುವ ಪ್ರತಿಕಾಯಗಳನ್ನು ಅಳೆಯುತ್ತದೆ.",
            "purpose": "ಇತ್ತೀಚಿನ ಗಂಟಲು ಸೋಂಕಿನ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ತಿಳಿಯಲು."
        },
        "hi": {
            "meaning": "हाल के स्ट्रेप्टोकोकल बैक्टीरिया संक्रमण के बाद बने एंटीबॉडी को मापता है।",
            "purpose": "हाल के गले के संक्रमण के बाद की प्रतिक्रिया की जांच करता है।"
        }
    },
    {
        "term": "Ammonia",
        "aliases": ["Plasma Ammonia", "NH3"],
        "abbreviation": "NH3",
        "full_form": "Plasma Ammonia",
        "category": "Liver Function",
        "body_system": "Liver & Digestive System",
        "pronunciation": "uh-moh-nee-uh",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "A nitrogen waste compound processed by the liver into urea for removal in urine.",
            "purpose": "Checked in specialized liver or metabolic evaluations."
        },
        "kn": {
            "meaning": "ಯಕೃತ್ತಿನಿಂದ ಯೂರಿಯಾ ಆಗಿ ಪರಿವರ್ತಿಸಲ್ಪಡುವ ನೈಟ್ರೋಜನ್ ತ್ಯಾಜ್ಯ ಪದಾರ್ಥ.",
            "purpose": "ವಿಶೇಷ ಯಕೃತ್ತು ಮತ್ತು ಚಯಾಪಚಯ ಪರೀಕ್ಷೆಗಳಲ್ಲಿ ಬಳಸಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "एक नाइट्रोजन अपशिष्ट यौगिक जिसे लिवर यूरिया में बदलता है।",
            "purpose": "विशेष लिवर या चयापचय मूल्यांकन में जांचा जाता है।"
        }
    },
    {
        "term": "Direct Coombs Test",
        "aliases": ["DAT", "Direct Antiglobulin Test"],
        "abbreviation": "DAT",
        "full_form": "Direct Antiglobulin Test",
        "category": "Complete Blood Count",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "koomz test",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Checks whether antibodies are attached to red blood cells.",
            "purpose": "Used when evaluating red blood cell breakdown or blood compatibility."
        },
        "kn": {
            "meaning": "ಕೆಂಪು ರಕ್ತ ಕಣಗಳಿಗೆ ಪ್ರತಿಕಾಯಗಳು ಅಂಟಿಕೊಂಡಿವೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸುವ ಪರೀಕ್ಷೆ.",
            "purpose": "ರಕ್ತದ ಹೊಂದಾಣಿಕೆ ಮತ್ತು ರಕ್ತ ಕಣಗಳ ಸ್ಥಿತಿಯನ್ನು ಅಳೆಯಲು."
        },
        "hi": {
            "meaning": "जांचता है कि क्या लाल रक्त कोशिकाओं से एंटीबॉडी जुड़े हुए हैं।",
            "purpose": "रक्त अनुकूलता और कोशिका टूटने के मूल्यांकन में उपयोग किया जाता है।"
        }
    },
    {
        "term": "Peripheral Blood Smear",
        "aliases": ["PBS", "PS", "Blood Film"],
        "abbreviation": "PBS",
        "full_form": "Peripheral Blood Smear",
        "category": "Complete Blood Count",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "puh-rif-er-ul blud smeer",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Microscopic examination of a thin drop of blood to directly inspect cell shape, size, and maturity.",
            "purpose": "Adds visual detail to automated CBC numbers."
        },
        "kn": {
            "meaning": "ರಕ್ತದ ಕಣಗಳ ಆಕಾರ ಮತ್ತು ಗಾತ್ರವನ್ನು ಸೂಕ್ಷ್ಮದರ್ಶಕದ ಮೂಲಕ ನೇರವಾಗಿ ಪರಿಶೀಲಿಸುವುದು.",
            "purpose": "ಸಿಬಿಸಿ ಸಂಖ್ಯೆಗಳಿಗೆ ಹೆಚ್ಚುವರಿ ವಿವರ ನೀಡುತ್ತದೆ."
        },
        "hi": {
            "meaning": "कोशिकाओं के आकार और बनावट को देखने के लिए रक्त की एक पतली बूंद की सूक्ष्मदर्शी जांच।",
            "purpose": "स्वचालित सीबीसी संख्याओं में दृश्य विवरण जोड़ता है।"
        }
    },
    {
        "term": "Sputum AFB",
        "aliases": ["AFB Smear", "Acid Fast Bacilli"],
        "abbreviation": "AFB",
        "full_form": "Acid-Fast Bacilli Smear",
        "category": "Microbiology",
        "body_system": "Lungs & Respiratory System",
        "pronunciation": "ay-ef-bee",
        "source": "CDC / MedlinePlus",
        "en": {
            "meaning": "A microbiology stain checking respiratory sputum for acid-fast bacteria such as tuberculosis.",
            "purpose": "Screens chronic cough samples; 'Negative' means none were seen."
        },
        "kn": {
            "meaning": "ಕಫದಲ್ಲಿ ಕ್ಷಯರೋಗದಂತಹ ಬ್ಯಾಕ್ಟೀರಿಯಾಗಳಿವೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸುವ ಪರೀಕ್ಷೆ; 'ನೆಗೆಟಿವ್' ಎಂದರೆ ಕಂಡುಬಂದಿಲ್ಲ ಎಂದರ್ಥ.",
            "purpose": "ದೀರ್ಘಕಾಲದ ಕೆಮ್ಮಿನ ಪರೀಕ್ಷೆಯಲ್ಲಿ ಬಳಸಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "टीबी जैसे एसिड-फास्ट बैक्टीरिया के लिए बलगम की जांच; 'नेगेटिव' का अर्थ है कोई जीवाणु नहीं दिखा।",
            "purpose": "लंबे समय तक खांसी के नमूनों की जांच करता है।"
        }
    },
    {
        "term": "Culture and Sensitivity",
        "aliases": ["C/S", "Urine Culture", "Blood Culture"],
        "abbreviation": "C/S",
        "full_form": "Microbial Culture and Antibiotic Sensitivity",
        "category": "Microbiology",
        "body_system": "General",
        "pronunciation": "kul-cher and sen-sih-tiv-ih-tee",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Grows any bacteria present in a sample to identify them and see which medicines can treat them; 'No growth' means no bacterial growth occurred.",
            "purpose": "Guides targeted infection care."
        },
        "kn": {
            "meaning": "ಮಾದರಿಯಲ್ಲಿರುವ ಬ್ಯಾಕ್ಟೀರಿಯಾವನ್ನು ಗುರುತಿಸುವ ಪರೀಕ್ಷೆ; 'ನೋ ಗ್ರೋತ್' ಎಂದರೆ ಯಾವುದೇ ಬ್ಯಾಕ್ಟೀರಿಯಾ ಬೆಳೆದಿಲ್ಲ ಎಂದರ್ಥ.",
            "purpose": "ಸೋಂಕಿನ ನಿಖರ ಚಿಕಿತ್ಸೆಗೆ ವೈದ್ಯರಿಗೆ ಮಾರ್ಗದರ್ಶನ ನೀಡುತ್ತದೆ."
        },
        "hi": {
            "meaning": "नमूने में मौजूद बैक्टीरिया की पहचान करने वाला परीक्षण; 'नो ग्रोथ' का अर्थ है कि कोई बैक्टीरिया नहीं मिला।",
            "purpose": "संक्रमण के सटीक उपचार में मार्गदर्शन करता है।"
        }
    },
    {
        "term": "Subclinical Hypothyroidism",
        "aliases": [],
        "abbreviation": None,
        "full_form": "Subclinical Hypothyroidism",
        "category": "Thyroid Profile",
        "body_system": "Thyroid & Endocrine",
        "pronunciation": "sub-klin-ih-kul",
        "source": "NIDDK (NIH)",
        "en": {
            "meaning": "Mildly elevated TSH while T3 and T4 thyroid hormone levels remain within the reference range.",
            "purpose": "Describes mild thyroid compensation often monitored before deciding treatment."
        },
        "kn": {
            "meaning": "T3 ಮತ್ತು T4 ಸಾಮಾನ್ಯವಾಗಿದ್ದರೂ TSH ಮಟ್ಟವು ಸ್ವಲ್ಪ ಹೆಚ್ಚಾಗಿರುವ ಸೌಮ್ಯ ಥೈರಾಯ್ಡ್ ಸ್ಥಿತಿ.",
            "purpose": "ಸೌಮ್ಯ ಥೈರಾಯ್ಡ್ ಬದಲಾವಣೆಯನ್ನು ವಿವರಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "हल्का बढ़ा हुआ TSH जबकि T3 और T4 हार्मोन सामान्य सीमा के भीतर रहते हैं।",
            "purpose": "हल्के थायरॉयड बदलाव का वर्णन करता है।"
        }
    },
    {
        "term": "Euthyroid",
        "aliases": ["Euthyroid State"],
        "abbreviation": None,
        "full_form": "Euthyroid (Normal Thyroid Function)",
        "category": "Thyroid Profile",
        "body_system": "Thyroid & Endocrine",
        "pronunciation": "yoo-thy-royd",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "Normal thyroid gland function with balanced thyroid hormone levels.",
            "purpose": "Reassuring summary term on thyroid reports."
        },
        "kn": {
            "meaning": "ಸಾಮಾನ್ಯ ಮತ್ತು ಸಮತೋಲಿತ ಥೈರಾಯ್ಡ್ ಗ್ರಂಥಿಯ ಕಾರ್ಯಕ್ಷಮತೆ.",
            "purpose": "ಆರೋಗ್ಯಕರ ಥೈರಾಯ್ಡ್ ಸ್ಥಿತಿಯನ್ನು ಸೂಚಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "संतुलित थायरॉयड हार्मोन स्तर के साथ सामान्य थायरॉयड कार्य।",
            "purpose": "थायरॉयड रिपोर्ट में सामान्य स्थिति दर्शाने वाला शब्द।"
        }
    },
    {
        "term": "Normoglycaemia",
        "aliases": ["Normoglycemia", "Euglycaemia"],
        "abbreviation": None,
        "full_form": "Normoglycaemia",
        "category": "Blood Sugar",
        "body_system": "Endocrine & Metabolic",
        "pronunciation": "nor-moh-gly-see-mee-uh",
        "source": "WHO",
        "en": {
            "meaning": "Blood sugar levels within the normal expected range.",
            "purpose": "Clinical term meaning balanced blood glucose."
        },
        "kn": {
            "meaning": "ರಕ್ತದ ಸಕ್ಕರೆ ಮಟ್ಟವು ಸಾಮಾನ್ಯ ವ್ಯಾಪ್ತಿಯಲ್ಲಿರುವುದು.",
            "purpose": "ಸಮತೋಲಿತ ರಕ್ತದ ಸಕ್ಕರೆ ಮಟ್ಟವನ್ನು ಸೂಚಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "सामान्य अपेक्षाकृत सीमा के भीतर रक्त शर्करा का स्तर।",
            "purpose": "संतुलित रक्त शर्करा के लिए चिकित्सीय शब्द।"
        }
    },
    {
        "term": "Prediabetes Range",
        "aliases": ["Impaired Fasting Glucose", "IFG", "IGT"],
        "abbreviation": "IFG / IGT",
        "full_form": "Impaired Fasting Glucose / Glucose Tolerance",
        "category": "Blood Sugar",
        "body_system": "Endocrine & Metabolic",
        "pronunciation": "pree-dy-uh-bee-teez",
        "source": "CDC / ADA",
        "en": {
            "meaning": "Blood sugar or HbA1c readings higher than typical normal values but below diabetes diagnostic thresholds.",
            "purpose": "Signals an opportunity for lifestyle discussion with a clinician."
        },
        "kn": {
            "meaning": "ರಕ್ತದ ಸಕ್ಕರೆ ಅಥವಾ HbA1c ಮಟ್ಟವು ಸಾಮಾನ್ಯಕ್ಕಿಂತ ಸ್ವಲ್ಪ ಹೆಚ್ಚಿದ್ದು ಮಧುಮೇಹದ ಮಟ್ಟಕ್ಕಿಂತ ಕಡಿಮೆಯಿರುವುದು.",
            "purpose": "ಜೀವನಶೈಲಿ ಬದಲಾವಣೆಯ ಬಗ್ಗೆ ವೈದ್ಯರೊಂದಿಗೆ ಚರ್ಚಿಸಲು ಸೂಚಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "रक्त शर्करा या HbA1c स्तर सामान्य से अधिक लेकिन मधुमेह की सीमा से कम होना।",
            "purpose": "चिकित्सक से जीवनशैली पर चर्चा करने का संकेत देता है।"
        }
    },
    {
        "term": "Spleen",
        "aliases": ["Splenic"],
        "abbreviation": None,
        "full_form": "Spleen",
        "category": "Radiology & Imaging",
        "body_system": "Blood & Circulatory System",
        "pronunciation": "spleen",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "An upper-left abdominal organ that filters old blood cells and supports the immune system.",
            "purpose": "Routinely measured on abdominal ultrasound and CT scans."
        },
        "kn": {
            "meaning": "ಹಳೆಯ ರಕ್ತ ಕಣಗಳನ್ನು ಶೋಧಿಸುವ ಮತ್ತು ರೋಗನಿರೋಧಕ ಶಕ್ತಿಗೆ ಸಹಾಯ ಮಾಡುವ ಹೊಟ್ಟೆಯ ಎಡ ಮೇಲ್ಭಾಗದ ಅಂಗ.",
            "purpose": "ಹೊಟ್ಟೆಯ ಅಲ್ಟ್ರಾಸೌಂಡ್‌ನಲ್ಲಿ ಇದರ ಗಾತ್ರವನ್ನು ಪರಿಶೀಲಿಸಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "ऊपरी बाएं पेट का एक अंग जो पुरानी रक्त कोशिकाओं को छानता है और प्रतिरक्षा प्रणाली का समर्थन करता है।",
            "purpose": "पेट के अल्ट्रासाउंड और सीटी स्कैन में नियमित रूप से मापा जाता है।"
        }
    },
    {
        "term": "Gallbladder",
        "aliases": ["GB", "Cholecyst"],
        "abbreviation": "GB",
        "full_form": "Gallbladder",
        "category": "Radiology & Imaging",
        "body_system": "Liver & Digestive System",
        "pronunciation": "gawl-blad-er",
        "source": "NIDDK (NIH)",
        "en": {
            "meaning": "A small pear-shaped pouch under the liver that stores bile to help digest fatty foods.",
            "purpose": "Examined on ultrasound for wall thickness and stones."
        },
        "kn": {
            "meaning": "ಕೊಬ್ಬಿನ ಆಹಾರವನ್ನು ಜೀರ್ಣಿಸಲು ಸಹಾಯ ಮಾಡುವ ಪಿತ್ತರಸವನ್ನು ಸಂಗ್ರಹಿಸುವ ಯಕೃತ್ತಿನ ಕೆಳಗಿರುವ ಸಣ್ಣ ಚೀಲ.",
            "purpose": "ಕಲ್ಲುಗಳು ಮತ್ತು ಗೋಡೆಯ ದಪ್ಪವನ್ನು ಅಲ್ಟ್ರಾಸೌಂಡ್‌ನಲ್ಲಿ ಪರಿಶೀಲಿಸಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "लिवर के नीचे नाशपाती के आकार की छोटी थैली जो वसा पचाने के लिए पित्त संग्रहीत करती है।",
            "purpose": "पथरी और दीवार की मोटाई के लिए अल्ट्रासाउंड में जांचा जाता है।"
        }
    },
    {
        "term": "Pancreas",
        "aliases": ["Pancreatic"],
        "abbreviation": None,
        "full_form": "Pancreas",
        "category": "Radiology & Imaging",
        "body_system": "Liver & Digestive System",
        "pronunciation": "pan-kree-us",
        "source": "NIDDK (NIH)",
        "en": {
            "meaning": "An organ behind the stomach that produces digestive enzymes and blood-sugar hormones such as insulin.",
            "purpose": "Visualized on abdominal ultrasound and CT reports."
        },
        "kn": {
            "meaning": "ಜೀರ್ಣಕಾರಿ ಕಿಣ್ವಗಳು ಮತ್ತು ಇನ್ಸುಲಿನ್ ಹಾರ್ಮೋನ್ ಉತ್ಪಾದಿಸುವ ಹೊಟ್ಟೆಯ ಹಿಂಭಾಗದ ಅಂಗ.",
            "purpose": "ಹೊಟ್ಟೆಯ ಸ್ಕ್ಯಾನ್ ವರದಿಗಳಲ್ಲಿ ಇದರ ನೋಟವನ್ನು ದಾಖಲಿಸಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "पेट के पीछे स्थित एक अंग जो पाचन एंजाइम और इंसुलिन जैसे हार्मोन बनाता है।",
            "purpose": "पेट के अल्ट्रासाउंड और सीटी रिपोर्ट में देखा जाता है।"
        }
    },
    {
        "term": "Urinary Bladder",
        "aliases": ["Bladder"],
        "abbreviation": "UB",
        "full_form": "Urinary Bladder",
        "category": "Radiology & Imaging",
        "body_system": "Kidneys & Urinary System",
        "pronunciation": "yoor-ih-nair-ee blad-er",
        "source": "NIDDK (NIH)",
        "en": {
            "meaning": "The muscular sac in the pelvis that holds urine until urination.",
            "purpose": "Assessed on ultrasound for wall smoothness and complete emptying."
        },
        "kn": {
            "meaning": "ಮೂತ್ರವನ್ನು ಸಂಗ್ರಹಿಸಿಡುವ ಸೊಂಟದ ಭಾಗದ ಸ್ನಾಯು ಚೀಲ.",
            "purpose": "ಗೋಡೆಯ ನಯತೆ ಮತ್ತು ಮೂತ್ರ ಖಾಲಿಯಾಗುವಿಕೆಯನ್ನು ಅಲ್ಟ್ರಾಸೌಂಡ್‌ನಲ್ಲಿ ಪರೀಕ್ಷಿಸಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "श्रोणि में स्थित मांसपेशीय थैली जो पेशाब करने तक मूत्र को रोकती है।",
            "purpose": "दीवार की चिकनाई और खाली होने की जांच के लिए अल्ट्रासाउंड में देखा जाता है।"
        }
    },
    {
        "term": "Aorta",
        "aliases": ["Abdominal Aorta", "Thoracic Aorta"],
        "abbreviation": None,
        "full_form": "Aorta",
        "category": "Radiology & Imaging",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "ay-or-tuh",
        "source": "NHLBI (NIH)",
        "en": {
            "meaning": "The largest artery in the body, carrying oxygen-rich blood directly from the heart to the body.",
            "purpose": "Checked on chest X-ray, ultrasound, or CT for normal width and wall contour."
        },
        "kn": {
            "meaning": "ಹೃದಯದಿಂದ ದೇಹದ ಎಲ್ಲಾ ಭಾಗಗಳಿಗೆ ಆಮ್ಲಜನಕಯುಕ್ತ ರಕ್ತವನ್ನು ಸಾಗಿಸುವ ದೇಹದ ಅತಿ ದೊಡ್ಡ ಅಪಧಮನಿ.",
            "purpose": "ಸ್ಕ್ಯಾನ್‌ಗಳಲ್ಲಿ ಇದರ ಗಾತ್ರ ಸಾಮಾನ್ಯವಾಗಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "शरीर की सबसे बड़ी धमनी, जो हृदय से ऑक्सीजन युक्त रक्त पूरे शरीर में ले जाती है।",
            "purpose": "सामान्य चौड़ाई के लिए एक्स-रे, अल्ट्रासाउंड या सीटी पर जांचा जाता है।"
        }
    },
    {
        "term": "Pleural Space",
        "aliases": ["Pleura"],
        "abbreviation": None,
        "full_form": "Pleural Cavity",
        "category": "Radiology & Imaging",
        "body_system": "Lungs & Respiratory System",
        "pronunciation": "ploor-ul spays",
        "source": "NHLBI (NIH)",
        "en": {
            "meaning": "The thin membrane space surrounding the lungs that allows smooth expansion during breathing.",
            "purpose": "Checked on chest imaging for excess fluid or air."
        },
        "kn": {
            "meaning": "ಉಸಿರಾಟದ ಸಮಯದಲ್ಲಿ ಶ್ವಾಸಕೋಶಗಳು ಸುಲಭವಾಗಿ ಹಿಗ್ಗಲು ಸಹಾಯ ಮಾಡುವ ಸುತ್ತಲಿನ ತೆಳುವಾದ ಪೊರೆ.",
            "purpose": "ದ್ರವ ಅಥವಾ ಗಾಳಿ ಸಂಗ್ರಹವಾಗಿದೆಯೇ ಎಂದು ಎದೆಯ ಸ್ಕ್ಯಾನ್‌ನಲ್ಲಿ ನೋಡಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "फेफड़ों के चारों ओर की पतली झिल्ली वाली जगह जो सांस लेने के दौरान सुचारु विस्तार में मदद करती है।",
            "purpose": "अतिरिक्त तरल या हवा के लिए चेस्ट इमेजिंग में जांचा जाता है।"
        }
    },
    {
        "term": "Diaphragm",
        "aliases": ["Hemidiaphragm"],
        "abbreviation": None,
        "full_form": "Diaphragm",
        "category": "Radiology & Imaging",
        "body_system": "Lungs & Respiratory System",
        "pronunciation": "dy-uh-fram",
        "source": "NHLBI (NIH)",
        "en": {
            "meaning": "The dome-shaped breathing muscle separating the chest from the abdomen.",
            "purpose": "Checked on chest X-ray for normal smooth contour."
        },
        "kn": {
            "meaning": "ಎದೆ ಮತ್ತು ಹೊಟ್ಟೆಯನ್ನು ಬೇರ್ಪಡಿಸುವ ಗುಮ್ಮಟಾಕಾರದ ಉಸಿರಾಟದ ಸ್ನಾಯು (ವಪೆ).",
            "purpose": "ಎದೆಯ ಎಕ್ಸ್-ರೇಯಲ್ಲಿ ಇದರ ಆಕಾರವನ್ನು ಪರಿಶೀಲಿಸಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "छाती और पेट को अलग करने वाली गुंबद के आकार की श्वसन मांसपेशी।",
            "purpose": "चेस्ट एक्स-रे में सामान्य आकार की जांच के लिए।"
        }
    },
    {
        "term": "Mediastinum",
        "aliases": ["Mediastinal"],
        "abbreviation": None,
        "full_form": "Mediastinum",
        "category": "Radiology & Imaging",
        "body_system": "Heart & Blood Vessels",
        "pronunciation": "mee-dee-uh-sty-num",
        "source": "RadiologyInfo / RSNA",
        "en": {
            "meaning": "The central compartment of the chest between the lungs containing the heart, major vessels, and windpipe.",
            "purpose": "Evaluated on chest X-ray and CT for normal position and width."
        },
        "kn": {
            "meaning": "ಹೃದಯ, ಪ್ರಮುಖ ರಕ್ತನಾಳಗಳು ಮತ್ತು ಶ್ವಾಸನಾಳವನ್ನು ಹೊಂದಿರುವ ಎರಡು ಶ್ವಾಸಕೋಶಗಳ ನಡುವಿನ ಎದೆಯ ಮಧ್ಯಭಾಗ.",
            "purpose": "ಎದೆಯ ಎಕ್ಸ್-ರೇ ಮತ್ತು ಸಿಟಿ ಸ್ಕ್ಯಾನ್‌ನಲ್ಲಿ ಮಧ್ಯದ ರಚನೆಗಳನ್ನು ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "फेफड़ों के बीच छाती का केंद्रीय भाग जिसमें हृदय, प्रमुख रक्त वाहिकाएं और श्वास नली होती है।",
            "purpose": "सामान्य स्थिति और चौड़ाई के लिए चेस्ट एक्स-रे और सीटी पर मूल्यांकन किया जाता है।"
        }
    },
    {
        "term": "Trachea",
        "aliases": ["Tracheal"],
        "abbreviation": None,
        "full_form": "Trachea (Windpipe)",
        "category": "Radiology & Imaging",
        "body_system": "Lungs & Respiratory System",
        "pronunciation": "tray-kee-uh",
        "source": "NHLBI (NIH)",
        "en": {
            "meaning": "The main airway tube carrying air from the throat to the lungs; normally centred in the chest.",
            "purpose": "Checked on chest X-rays to confirm central position."
        },
        "kn": {
            "meaning": "ಗಂಟಲಿನಿಂದ ಶ್ವಾಸಕೋಶಗಳಿಗೆ ಗಾಳಿಯನ್ನು ಸಾಗಿಸುವ ಮುಖ್ಯ ಶ್ವಾಸನಾಳ.",
            "purpose": "ಎದೆಯ ಎಕ್ಸ್-ರೇಯಲ್ಲಿ ಮಧ್ಯಭಾಗದ ಸ್ಥಿತಿಯನ್ನು ಖಚಿತಪಡಿಸಲು."
        },
        "hi": {
            "meaning": "गले से फेफड़ों तक हवा ले जाने वाली मुख्य वायु नली; सामान्यतः छाती के बीच में स्थित होती है।",
            "purpose": "केंद्रीय स्थिति की पुष्टि के लिए चेस्ट एक्स-रे में जांचा जाता है।"
        }
    },
    {
        "term": "Hilum",
        "aliases": ["Bilateral Hila", "Hilar"],
        "abbreviation": None,
        "full_form": "Pulmonary Hilum",
        "category": "Radiology & Imaging",
        "body_system": "Lungs & Respiratory System",
        "pronunciation": "hy-lum",
        "source": "RadiologyInfo / RSNA",
        "en": {
            "meaning": "The root area of each lung where major airways and blood vessels enter.",
            "purpose": "Checked on chest imaging for vessel and lymph node symmetry."
        },
        "kn": {
            "meaning": "ಪ್ರತಿ ಶ್ವಾಸಕೋಶಕ್ಕೆ ಪ್ರಮುಖ ಗಾಳಿನಾಳಗಳು ಮತ್ತು ರಕ್ತನಾಳಗಳು ಪ್ರವೇಶಿಸುವ ಮೂಲ ಪ್ರದೇಶ.",
            "purpose": "ಎದೆಯ ಎಕ್ಸ್-ರೇಯಲ್ಲಿ ಸಮರೂಪತೆಯನ್ನು ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "प्रत्येक फेफड़े का वह क्षेत्र जहां प्रमुख वायुमार्ग और रक्त वाहिकाएं प्रवेश करती हैं।",
            "purpose": "वाहिका और लिम्फ नोड समरूपता के लिए चेस्ट इमेजिंग में जांचा जाता है।"
        }
    },
    {
        "term": "Cervical Spine",
        "aliases": ["C-Spine", "C1-C7"],
        "abbreviation": "C-Spine",
        "full_form": "Cervical Spine (Neck Vertebrae)",
        "category": "Radiology & Imaging",
        "body_system": "Skeletal System",
        "pronunciation": "ser-vih-kul spyne",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "The seven stacked neck bones (C1 through C7) supporting the head and protecting the upper spinal cord.",
            "purpose": "Evaluated on neck X-ray or MRI."
        },
        "kn": {
            "meaning": "ತಲೆಯನ್ನು ಬೆಂಬಲಿಸುವ ಮತ್ತು ಮೇಲಿನ ಬೆನ್ನುಹುರಿಯನ್ನು ರಕ್ಷಿಸುವ ಕುತ್ತಿಗೆಯ ಏಳು ಮೂಳೆಗಳು (C1–C7).",
            "purpose": "ಕುತ್ತಿಗೆಯ ಎಕ್ಸ್-ರೇ ಅಥವಾ ಎಂಆರ್‌ಐನಲ್ಲಿ ಪರಿಶೀಲಿಸಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "सिर को सहारा देने वाली और ऊपरी रीढ़ की हड्डी की रक्षा करने वाली गर्दन की सात हड्डियां (C1–C7)।",
            "purpose": "गर्दन के एक्स-रे या एमआरआई में मूल्यांकन किया जाता है।"
        }
    },
    {
        "term": "Lumbar Spine",
        "aliases": ["L-Spine", "L1-L5", "Lumbosacral Spine"],
        "abbreviation": "L-Spine",
        "full_form": "Lumbar Spine (Lower Back Vertebrae)",
        "category": "Radiology & Imaging",
        "body_system": "Skeletal System",
        "pronunciation": "lum-bar spyne",
        "source": "MedlinePlus (NIH)",
        "en": {
            "meaning": "The five lower-back vertebrae (L1 through L5) that carry upper-body weight.",
            "purpose": "Commonly examined on lower-back MRI or X-ray."
        },
        "kn": {
            "meaning": "ದೇಹದ ಮೇಲ್ಭಾಗದ ತೂಕವನ್ನು ಹೊರುವ ಸೊಂಟದ ಕೆಳಭಾಗದ ಐದು ಬೆನ್ನುಮೂಳೆಗಳು (L1–L5).",
            "purpose": "ಬೆನ್ನುನೋವಿನ ಎಂಆರ್‌ಐ ಅಥವಾ ಎಕ್ಸ್-ರೇ ವರದಿಗಳಲ್ಲಿ ಪರಿಶೀಲಿಸಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "निचली पीठ की पांच कशेरुकाएं (L1–L5) जो ऊपरी शरीर का वजन उठाती हैं।",
            "purpose": "निचली पीठ के एमआरआई या एक्स-रे में सामान्य रूप से जांचा जाता है।"
        }
    },
    {
        "term": "Lordosis",
        "aliases": ["Lumbar Lordosis", "Cervical Lordosis"],
        "abbreviation": None,
        "full_form": "Spinal Lordotic Curvature",
        "category": "Radiology & Imaging",
        "body_system": "Skeletal System",
        "pronunciation": "lor-doh-sis",
        "source": "NIAMS (NIH)",
        "en": {
            "meaning": "The natural gentle inward curve of the neck or lower back spine ('preserved' means normal curve).",
            "purpose": "Alignment description on spine X-ray or MRI; straightening can reflect muscle spasm."
        },
        "kn": {
            "meaning": "ಕುತ್ತಿಗೆ ಅಥವಾ ಸೊಂಟದ ಬೆನ್ನುಮೂಳೆಯ ಸಹಜ ಒಳಮುಖ ಬಾಗು ('ಪ್ರಿಸರ್ವ್ಡ್' ಎಂದರೆ ಸಾಮಾನ್ಯವಾಗಿದೆ).",
            "purpose": "ಬೆನ್ನುಮೂಳೆಯ ಜೋಡಣೆಯನ್ನು ವಿವರಿಸುತ್ತದೆ."
        },
        "hi": {
            "meaning": "गर्दन या निचली पीठ की रीढ़ का स्वाभाविक हल्का वक्र ('प्रिजर्व्ड' का अर्थ सामान्य वक्र है)।",
            "purpose": "रीढ़ के एक्स-रे या एमआरआई में संरेखण का वर्णन।"
        }
    },
    {
        "term": "Meniscus",
        "aliases": ["Medial Meniscus", "Lateral Meniscus"],
        "abbreviation": None,
        "full_form": "Knee Meniscus Cartilage",
        "category": "Radiology & Imaging",
        "body_system": "Skeletal System",
        "pronunciation": "meh-nis-kus",
        "source": "NIAMS (NIH)",
        "en": {
            "meaning": "C-shaped shock-absorbing cartilage pads inside the knee joint.",
            "purpose": "Evaluated on knee MRI for wear or tears."
        },
        "kn": {
            "meaning": "ಮಂಡಿಯ ಕೀಲಿನ ಒಳಗಿರುವ ಆಘಾತ ತಡೆಯುವ ಸಿ-ಆಕಾರದ ಮೃದ್ವಸ್ಥಿ.",
            "purpose": "ಮಂಡಿಯ ಎಂಆರ್‌ಐ ವರದಿಯಲ್ಲಿ ಪರೀಕ್ಷಿಸಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "घुटने के जोड़ के अंदर C-आकार के शॉक-एब्जॉर्बिंग कार्टिलेज पैड।",
            "purpose": "घुटने के एमआरआई में घिसाव या चोट की जांच के लिए।"
        }
    },
    {
        "term": "Anterior Cruciate Ligament",
        "aliases": ["ACL"],
        "abbreviation": "ACL",
        "full_form": "Anterior Cruciate Ligament",
        "category": "Radiology & Imaging",
        "body_system": "Skeletal System",
        "pronunciation": "ay-see-el",
        "source": "NIAMS (NIH)",
        "en": {
            "meaning": "A major stabilizing band inside the knee joint connecting the thigh bone to the shin bone.",
            "purpose": "Checked on knee MRI for integrity ('intact' means normal)."
        },
        "kn": {
            "meaning": "ತೊಡೆಯ ಮೂಳೆ ಮತ್ತು ಮೊಣಕಾಲಿನ ಕೆಳಗಿನ ಮೂಳೆಯನ್ನು ಸೇರಿಸುವ ಮಂಡಿಯ ಪ್ರಮುಖ ಸ್ನಾಯುಬಂಧ.",
            "purpose": "ಮಂಡಿಯ ಎಂಆರ್‌ಐನಲ್ಲಿ ಇದರ ಸ್ಥಿತಿಯನ್ನು ಪರಿಶೀಲಿಸಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "घुटने के जोड़ के अंदर का एक प्रमुख स्थिर करने वाला लिगामेंट।",
            "purpose": "घुटने के एमआरआई में इसकी स्थिति जांची जाती है ('इंटैक्ट' का अर्थ सामान्य है)।"
        }
    },
    {
        "term": "Focal Lesion",
        "aliases": ["Lesion", "Space Occupying Lesion", "SOL"],
        "abbreviation": "SOL",
        "full_form": "Focal Lesion / Space-Occupying Lesion",
        "category": "Radiology & Imaging",
        "body_system": "General",
        "pronunciation": "foh-kul lee-zhun",
        "source": "RadiologyInfo / RSNA",
        "en": {
            "meaning": "A localized area of tissue that looks different from surrounding tissue; reports often state 'no focal lesion' when completely clear.",
            "purpose": "Standard radiology term used to report presence or absence of localized spots."
        },
        "kn": {
            "meaning": "ಸುತ್ತಲಿನ ಅಂಗಾಂಶಕ್ಕಿಂತ ಭಿನ್ನವಾಗಿ ಕಾಣುವ ನಿರ್ದಿಷ್ಟ ಪ್ರದೇಶ; 'ನೋ ಫೋಕಲ್ ಲೀಷನ್' ಎಂದರೆ ಅಂತಹ ಯಾವುದೇ ಗುರುತು ಇಲ್ಲ ಎಂದರ್ಥ.",
            "purpose": "ಸ್ಕ್ಯಾನ್ ವರದಿಯಲ್ಲಿ ಸಾಮಾನ್ಯವಾಗಿ ಬಳಸಲಾಗುತ್ತದೆ."
        },
        "hi": {
            "meaning": "ऊतक का एक स्थानीय क्षेत्र जो आसपास के ऊतक से अलग दिखता है; 'नो फोकल लीजन' का अर्थ है कि कोई अलग धब्बा नहीं दिखा।",
            "purpose": "मानक रेडियोलॉजी शब्द।"
        }
    },
    {
        "term": "Incidental Finding",
        "aliases": ["Incidentaloma"],
        "abbreviation": None,
        "full_form": "Incidental Imaging Finding",
        "category": "Report Structure",
        "body_system": "General",
        "pronunciation": "in-sih-den-tul",
        "source": "RadiologyInfo / RSNA",
        "en": {
            "meaning": "Something noticed on a scan performed for a different reason—many incidental findings are harmless.",
            "purpose": "Helps patients understand secondary notes in scan reports."
        },
        "kn": {
            "meaning": "ಬೇರೆ ಕಾರಣಕ್ಕಾಗಿ ಮಾಡಿದ ಸ್ಕ್ಯಾನ್‌ನಲ್ಲಿ ಆಕಸ್ಮಿಕವಾಗಿ ಕಂಡುಬರುವ ಅಂಶ; ಇವುಗಳಲ್ಲಿ ಹೆಚ್ಚಿನವು ಹಾನಿಕಾರಕವಲ್ಲ.",
            "purpose": "ವರದಿಯಲ್ಲಿನ ಪೂರಕ ಟಿಪ್ಪಣಿಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳಲು."
        },
        "hi": {
            "meaning": "किसी अन्य कारण से किए गए स्कैन में अचानक दिखने वाला अवलोकन—इनमें से कई हानिरहित होते हैं।",
            "purpose": "स्कैन रिपोर्ट में अतिरिक्त टिप्पणियों को समझने में मदद करता है।"
        }
    },
    {
        "term": "Follow-Up / Serial Monitoring",
        "aliases": ["Follow up", "Repeat Testing"],
        "abbreviation": "F/U",
        "full_form": "Clinical Follow-Up",
        "category": "Report Structure",
        "body_system": "General",
        "pronunciation": "fol-oh up",
        "source": "NHS",
        "en": {
            "meaning": "Re-checking a test or scan after a period of time to observe stability or improvement.",
            "purpose": "Common recommendation in lab and imaging summaries."
        },
        "kn": {
            "meaning": "ಬದಲಾವಣೆ ಅಥವಾ ಸುಧಾರಣೆಯನ್ನು ಗಮನಿಸಲು ನಿರ್ದಿಷ್ಟ ಸಮಯದ ನಂತರ ಮತ್ತೆ ಪರೀಕ್ಷಿಸುವುದು.",
            "purpose": "ವರದಿಗಳಲ್ಲಿನ ಸಾಮಾನ್ಯ ಸಲಹಾ ಪದ."
        },
        "hi": {
            "meaning": "स्थिरता या सुधार देखने के लिए कुछ समय बाद परीक्षण या स्कैन की दोबारा जांच करना।",
            "purpose": "रिपोर्ट में सामान्य अनुशंसा शब्द।"
        }
    },
    {
        "term": "Critical Value / Alert Value",
        "aliases": ["Critical", "Panic Value"],
        "abbreviation": None,
        "full_form": "Critical Laboratory Value",
        "category": "Report Structure",
        "body_system": "General",
        "pronunciation": "krit-ih-kul val-yoo",
        "source": "CAP / Joint Commission",
        "en": {
            "meaning": "A test result flagged by the laboratory as far enough outside expected limits to warrant prompt clinician notification.",
            "purpose": "Ensures urgent laboratory findings are reviewed quickly by a healthcare professional."
        },
        "kn": {
            "meaning": "ವೈದ್ಯರ ತಕ್ಷಣದ ಗಮನಕ್ಕೆ ತರಬೇಕಾದಷ್ಟು ಸಾಮಾನ್ಯ ಮಿತಿಗಿಂತ ದೂರವಿರುವ ಪರೀಕ್ಷಾ ಫಲಿತಾಂಶ.",
            "purpose": "ತುರ್ತು ಪರೀಕ್ಷಾ ಫಲಿತಾಂಶಗಳನ್ನು ವೇಗವಾಗಿ ಪರಿಶೀಲಿಸಲು."
        },
        "hi": {
            "meaning": "प्रयोगशाला द्वारा चिह्नित ऐसा परिणाम जो अपेक्षाकृत सीमा से काफी दूर है और जिस पर चिकित्सक का शीघ्र ध्यान आवश्यक है।",
            "purpose": "तत्काल लैब निष्कर्षों की शीघ्र समीक्षा सुनिश्चित करता है।"
        }
    }
]

