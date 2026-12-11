import os
import json
import base64
import cv2
import numpy as np
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from PIL import Image
import tensorflow as tf

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "frontend"))
MODEL_PATH = os.path.join(BASE_DIR, "plantdoc_mobilenetv2.keras")
CLASSES_PATH = os.path.join(BASE_DIR, "class_names.json")

app = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path="")
CORS(app)

model = tf.keras.models.load_model(MODEL_PATH)
with open(CLASSES_PATH, "r") as f:
    class_names = json.load(f)


# 3-Tier Agricultural Treatment Database (Mild / Moderate / Severe)
TREATMENT_DB = {
    "healthy": {
        "en": [
            "Maintain balanced NPK fertilization and regular morning watering at the root zone.",
            "Inspect leaf undersides weekly for early signs of pests or fungal spots.",
            "Keep field weeds cleared to maintain good airflow between crops."
        ],
        "bn": [
            "সুষম এনপিকে (NPK) সার প্রয়োগ করুন এবং সকালে গাছের গোড়ায় নিয়মিত জল দিন।",
            "পোকা বা ছত্রাকের প্রাথমিক লক্ষণ দেখতে প্রতি সপ্তাহে পাতার নিচের দিক পরীক্ষা করুন।",
            "ফসলের মাঝে বাতাস চলাচলের জন্য জমির আগাছা পরিষ্কার রাখুন।"
        ],
        "hi": [
            "संतुलित एनपीके (NPK) खाद दें और सुबह के समय जड़ों में नियमित सिंचाई करें।",
            "कीटों या फंगस के शुरुआती लक्षणों के लिए हर सप्ताह पत्तों के नीचे जांच करें।",
            "फसल के बीच हवा के प्रवाह के लिए खेत से खरपतवार साफ रखें।"
        ]
    },
    "blight_fungal": {
        "mild": {
            "en": [
                "Prune and destroy infected lower leaves immediately to stop spore spread.",
                "Organic Spray: Mix 5 ml Neem oil + 2 drops soap in 1L water, or spray Trichoderma viride (5 g/L).",
                "Avoid overhead irrigation; water only at the soil base in the morning."
            ],
            "bn": [
                "ছত্রাক ছড়ানো বন্ধ করতে আক্রান্ত নিচের পাতাগুলো দ্রুত কেটে নষ্ট করুন।",
                "জৈব স্প্রে: ১ লিটার জলে ৫ মিলি নিম তেল ও ২ ফোঁটা সাবান মিশিয়ে অথবা ট্রাইকোডার্মা ভিরিডি (৫ গ্রাম/লিটার) স্প্রে করুন।",
                "উপর থেকে জল দেবেন না; সকালে সরাসরি গাছের গোড়ায় জল দিন।"
            ],
            "hi": [
                "फंगस फैलने से रोकने के लिए संक्रमित निचली पत्तियों को तुरंत काटकर नष्ट करें।",
                "जैविक स्प्रे: 1 लीटर पानी में 5 मिली नीम तेल + 2 बूंद साबुन, या ट्राइकोडर्मा विरिडी (5 ग्राम/लीटर) का छिड़काव करें।",
                "ऊपर से सिंचाई न करें; केवल सुबह जड़ों के पास पानी दें।"
            ]
        },
        "moderate": {
            "en": [
                "Fungicide Dosage: Spray Mancozeb 75% WP (2 g per liter of water) or Carbendazim (1 g/L) covering both leaf sides.",
                "Repeat spray after 10–12 days if humid weather continues.",
                "Remove heavily spotted leaves before spraying so the chemical reaches healthy foliage."
            ],
            "bn": [
                "ছত্রাকনাশক মাত্রা: ম্যানকোজেব ৭৫% WP (২ গ্রাম/লিটার জল) অথবা কার্বেন্ডাজিম (১ গ্রাম/লিটার) পাতার উভয় পাশে স্প্রে করুন।",
                "আর্দ্র আবহাওয়া থাকলে ১০–১২ দিন পর আবার স্প্রে করুন।",
                "স্প্রে করার আগে বেশি আক্রান্ত পাতাগুলো ছেঁটে ফেলুন।"
            ],
            "hi": [
                "फफूंदनाशी मात्रा: मैंकोज़ेब 75% WP (2 ग्राम/लीटर पानी) या कार्बेन्डाजिम (1 ग्राम/लीटर) पत्तों के दोनों तरफ छिड़कें।",
                "नमी वाला मौसम रहने पर 10–12 दिन बाद दोबारा छिड़काव करें।",
                "छिड़काव से पहले अधिक धब्बेदार पत्तियों को हटा दें।"
            ]
        },
        "severe": {
            "en": [
                "Containment Alert: Uproot and burn/bury severely blighted plants away from the field to save healthy crops.",
                "Protective Barrier: Spray Copper Oxychloride 50% WP (2.5 g/L) on surrounding healthy plants immediately.",
                "Do not compost infected stems and rotate with non-host crops next season."
            ],
            "bn": [
                "জরুরি সতর্কতা: সুস্থ ফসল বাঁচাতে মারাত্মক আক্রান্ত গাছগুলো উপড়ে জমি থেকে দূরে পুড়িয়ে বা মাটিতে পুঁতে ফেলুন।",
                "সুরক্ষা ব্যবস্থা: আশেপাশের সুস্থ গাছে দ্রুত কপার অক্সিক্লোরাইড ৫০% WP (২.৫ গ্রাম/লিটার) স্প্রে করুন।",
                "আক্রান্ত গাছ কম্পোস্টে ফেলবেন না এবং পরের মৌসুমে শস্য পর্যায় (Crop Rotation) মেনে চলুন।"
            ],
            "hi": [
                "आपातकालीन चेतावनी: स्वस्थ फसल बचाने के लिए गंभीर रूप से संक्रमित पौधों को उखाड़कर खेत से दूर नष्ट करें।",
                "सुरक्षा कवच: आसपास के स्वस्थ पौधों पर तुरंत कॉपर ऑक्सीक्लोराइड 50% WP (2.5 ग्राम/लीटर) का छिड़काव करें।",
                "संक्रमित अवशेषों को खाद में न डालें और अगले सीजन में फसल चक्र अपनाएं।"
            ]
        }
    },
    "mildew_rust": {
        "mild": {
            "en": [
                "Organic Spray: Mix 40% raw milk with 60% water and spray in morning sunlight.",
                "Dust light sulfur or cinnamon around affected spots and improve plant spacing."
            ],
            "bn": [
                "জৈব স্প্রে: ৪০% কাঁচা দুধ ও ৬০% জল মিশিয়ে সকালের রোদে পাতায় স্প্রে করুন।",
                "আক্রান্ত স্থানে হালকা গন্ধক বা দারুচিনি গুঁড়ো দিন এবং গাছের মাঝে ফাঁকা জায়গা রাখুন।"
            ],
            "hi": [
                "जैविक स्प्रे: 40% कच्चे दूध में 60% पानी मिलाकर सुबह की धूप में छिड़काव करें।",
                "प्रभावित हिस्सों पर हल्का सल्फर या दालचीनी छिड़कें और पौधों के बीच हवा का रास्ता बनाएं।"
            ]
        },
        "moderate": {
            "en": [
                "Fungicide Dosage: Spray Wettable Sulfur 80% WP (2–3 g/L water) or Hexaconazole (1 ml/L) in cool morning hours.",
                "Avoid spraying sulfur when temperatures exceed 32°C to prevent leaf burn."
            ],
            "bn": [
                "ছত্রাকনাশক মাত্রা: ওয়েটেবল সালফার ৮০% WP (২–৩ গ্রাম/লিটার) অথবা হেক্সাকোনাজল (১ মিলি/লিটার) ঠান্ডা সকালে স্প্রে করুন।",
                "তাপমাত্রা ৩২°C এর বেশি হলে সালফার স্প্রে করবেন না, এতে পাতা পুড়ে যেতে পারে।"
            ],
            "hi": [
                "फफूंदनाशी मात्रा: वेटेबल सल्फर 80% WP (2–3 ग्राम/लीटर) या हेक्साकोनाज़ोल (1 मिली/लीटर) सुबह ठंडे समय में छिड़कें।",
                "32°C से अधिक तापमान होने पर सल्फर का छिड़काव न करें।"
            ]
        },
        "severe": {
            "en": [
                "Remove heavily coated branches immediately and spray systemic fungicide (Propiconazole 25% EC at 1 ml/L).",
                "Sanitize pruning tools with alcohol/bleach before touching healthy plants."
            ],
            "bn": [
                "সাদা ছত্রাকে ঢাকা ডালপালা দ্রুত কেটে ফেলুন এবং প্রোপিকোনাজল ২৫% EC (১ মিলি/লিটার) স্প্রে করুন।",
                "সুস্থ গাছে হাত দেওয়ার আগে কাঁচি বা ছাঁটাই যন্ত্র জীবাণুমুক্ত করুন।"
            ],
            "hi": [
                "अधिक संक्रमित टहनियों को तुरंत काट दें और प्रोपिकोनाज़ोल 25% EC (1 मिली/लीटर) का छिड़काव करें।",
                "स्वस्थ पौधों को छूने से पहले छंटाई के औजारों को साफ करें।"
            ]
        }
    },
    "bacterial": {
        "mild": {
            "en": [
                "Stop overhead watering immediately; splashing water spreads bacteria rapidly.",
                "Apply turmeric paste on cut stems or spray garlic-water extract as an early antibacterial."
            ],
            "bn": [
                "উপর থেকে জল দেওয়া বন্ধ করুন; জলের ছিটায় ব্যাকটেরিয়া দ্রুত ছড়ায়।",
                "কাটা ডালে হলুদ বাটা লাগান অথবা প্রাথমিক প্রতিরোধে রসুনের জল স্প্রে করুন।"
            ],
            "hi": [
                "ऊपर से पानी देना तुरंत बंद करें; पानी की छींटों से बैक्टीरिया तेजी से फैलता है।",
                "कटी टहनियों पर हल्दी का लेप लगाएं या लहसुन के पानी का छिड़काव करें।"
            ]
        },
        "moderate": {
            "en": [
                "Bactericide Dosage: Spray Copper Oxychloride (2.5 g/L) + Streptocycline (0.1 g/L) in clean water.",
                "Work in healthy sections of the field first, and infected rows last."
            ],
            "bn": [
                "ব্যাকটেরিয়ানাশক মাত্রা: পরিষ্কার জলে কপার অক্সিক্লোরাইড (২.৫ গ্রাম/লিটার) + স্ট্রেপ্টোসাইক্লিন (০.১ গ্রাম/লিটার) মিশিয়ে স্প্রে করুন।",
                "জমিতে প্রথমে সুস্থ অংশে এবং শেষে আক্রান্ত সারিতে কাজ করুন।"
            ],
            "hi": [
                "बैक्टीरियानाशी मात्रा: साफ पानी में कॉपर ऑक्सीक्लोराइड (2.5 ग्राम/लीटर) + स्ट्रेप्टोसाइक्लिन (0.1 ग्राम/लीटर) मिलाकर छिड़कें।",
                "खेत में पहले स्वस्थ हिस्से में और अंत में संक्रमित कतारों में काम करें।"
            ]
        },
        "severe": {
            "en": [
                "Uproot severely wilted/spotted plants and destroy them outside the field.",
                "Drench surrounding soil with Copper Oxychloride (3 g/L) to limit soil-borne spread."
            ],
            "bn": [
                "মারাত্মক আক্রান্ত গাছ উপড়ে জমির বাইরে নষ্ট করুন।",
                "মাটিতে সংক্রমণ রুখতে আশেপাশের গোড়ায় কপার অক্সিক্লোরাইড (৩ গ্রাম/লিটার) জল ঢালুন।"
            ],
            "hi": [
                "गंभीर रूप से मुरझाए/संक्रमित पौधों को उखाड़कर खेत के बाहर नष्ट करें।",
                "मिट्टी में संक्रमण रोकने के लिए आसपास की जड़ों में कॉपर ऑक्सीक्लोराइड (3 ग्राम/लीटर) डालें।"
            ]
        }
    },
    "mites_pests": {
        "mild": {
            "en": [
                "Spray cold-pressed Neem oil (5 ml/L) + 2 drops liquid soap on leaf undersides at dusk.",
                "Use yellow sticky traps in the field to catch sap-sucking insects early."
            ],
            "bn": [
                "সন্ধ্যার সময় পাতার নিচে ৫ মিলি/লিটার নিম তেল ও ২ ফোঁটা তরল সাবান মিশিয়ে স্প্রে করুন।",
                "শোষক পোকা ধরার জন্য জমিতে হলুদ আঠালো ফাঁদ (Yellow Sticky Trap) ব্যবহার করুন।"
            ],
            "hi": [
                "शाम के समय पत्तों के नीचे 5 मिली/लीटर नीम तेल + 2 बूंद लिक्विड साबुन का छिड़काव करें।",
                "रस चूसने वाले कीटों को पकड़ने के लिए खेत में पीले चिपचिपे ट्रैप लगाएं।"
            ]
        },
        "moderate": {
            "en": [
                "Acaricide/Pest Control: Spray Dicofol (2 ml/L) or Abamectin / Spiromesifen as per label dosage.",
                "Ensure thorough coverage on the underside of leaves where mites lay eggs."
            ],
            "bn": [
                "কীটনাশক মাত্রা: মাকড় বা পোকা দমনে ডাইকোফল (২ মিলি/লিটার) অথবা অনুমোদিত মাকড়নাশক স্প্রে করুন।",
                "পাতার নিচের অংশ ভালোভাবে ভিজিয়ে স্প্রে করুন যেখানে পোকা ডিম পাড়ে।"
            ],
            "hi": [
                "कीटनाशक मात्रा: माइट्स या कीट नियंत्रण के लिए डाइकोफोल (2 मिली/लीटर) या अनुमोदित कीटनाशक छिड़कें।",
                "पत्तों के निचले हिस्से को अच्छी तरह भिगोएं जहाँ कीट अंडे देते हैं।"
            ]
        },
        "severe": {
            "en": [
                "Prune heavily webbed/curled shoots and apply targeted miticide twice at a 7-day interval.",
                "Avoid excess nitrogen fertilizer, which attracts soft-bodied sap-sucking pests."
            ],
            "bn": [
                "বেশি কুঁকড়ে যাওয়া ডগা ছেঁটে ফেলুন এবং ৭ দিন পর পর দুইবার মাকড়নাশক স্প্রে করুন।",
                "অতিরিক্ত নাইট্রোজেন সার প্রয়োগ বন্ধ করুন, এটি পোকা আকর্ষণ করে।"
            ],
            "hi": [
                "अधिक मुड़ी हुई टहनियों को काट दें और 7 दिन के अंतराल पर दो बार माइटनाशक छिड़कें।",
                "अधिक नाइट्रोजन खाद न डालें, इससे रस चूसने वाले कीट बढ़ते हैं।"
            ]
        }
    },
    "viral": {
        "mild": {
            "en": [
                "Viruses have no direct chemical cure—immediately control whiteflies/aphids using Neem oil (5 ml/L).",
                "Install yellow sticky traps around the crop border."
            ],
            "bn": [
                "ভাইরাসের সরাসরি কোনো ওষুধ নেই—বাহক সাদা মাছি দমনে দ্রুত নিম তেল (৫ মিলি/লিটার) স্প্রে করুন।",
                "জমির চারপাশে হলুদ আঠালো ফাঁদ বসান।"
            ],
            "hi": [
                "वायरस का कोई सीधा इलाज नहीं है—सफेद मक्खी रोकने के लिए तुरंत नीम तेल (5 मिली/लीटर) छिड़कें।",
                "खेत के किनारों पर पीले चिपचिपे ट्रैप लगाएं।"
            ]
        },
        "moderate": {
            "en": [
                "Vector Control: Spray Imidacloprid 17.8% SL (0.5 ml/L) to eliminate virus-carrying whiteflies/aphids.",
                "Remove and bury visibly curled/mosaic plants so insects don't spread the virus further."
            ],
            "bn": [
                "বাহক দমন: সাদা মাছি বা জাব পোকা দমনে ইমিডাক্লোপ্রিড ১৭.৮% SL (০.৫ মিলি/লিটার) স্প্রে করুন।",
                "ভাইরাস আক্রান্ত গাছ তুলে মাটিতে পুঁতে ফেলুন যাতে অন্য গাছে না ছড়ায়।"
            ],
            "hi": [
                "वाहक नियंत्रण: सफेद मक्खी खत्म करने के लिए इमिडाक्लोप्रिड 17.8% SL (0.5 मिली/लीटर) का छिड़काव करें।",
                "संक्रमित पौधों को उखाड़कर जमीन में दबा दें ताकि वायरस आगे न फैले।"
            ]
        },
        "severe": {
            "en": [
                "Urgent Rogueing: Uproot all severely affected plants into a sealed bag and dispose away from the farm.",
                "Spray vector insecticide on remaining healthy plants and use virus-resistant seeds next season."
            ],
            "bn": [
                "জরুরি ব্যবস্থা: মারাত্মক আক্রান্ত সব গাছ বস্তায় ভরে জমি থেকে দূরে নষ্ট করুন।",
                "বাকি সুস্থ গাছে কীটনাশক স্প্রে করুন এবং আগামী মৌসুমে ভাইরাস-সহনশীল বীজ ব্যবহার করুন।"
            ],
            "hi": [
                "तत्काल कार्रवाई: गंभीर रूप से प्रभावित सभी पौधों को बोरे में भरकर खेत से दूर नष्ट करें।",
                "बचे हुए स्वस्थ पौधों पर कीटनाशक छिड़कें और अगले सीजन में वायरस-रोधी बीज लगाएं।"
            ]
        }
    },
    "nutrient_yellowing": {
        "mild": {
            "en": [
                "Dissolve 1 tbsp Epsom salt (Magnesium Sulfate) in 1L water and apply at the root zone.",
                "Check soil moisture—yellowing lower leaves often indicate overwatering or poor drainage."
            ],
            "bn": [
                "১ লিটার জলে ১ টেবিল চামচ এপসম সল্ট গুলে গাছের গোড়ায় দিন।",
                "মাটির আর্দ্রতা পরীক্ষা করুন—অতিরিক্ত জল জমলে নিচের পাতা হলুদ হয়ে যায়।"
            ],
            "hi": [
                "1 लीटर पानी में 1 चम्मच एप्सम सॉल्ट घोलकर जड़ों में डालें।",
                "मिट्टी की नमी जांचें—अधिक पानी जमा होने से निचले पत्ते पीले पड़ने लगते हैं।"
            ]
        },
        "moderate": {
            "en": [
                "Foliar Feed: Spray NPK 19:19:19 (5 g/L water) + chelated micronutrients in early morning.",
                "Improve soil drainage and add well-rotted compost or vermicompost."
            ],
            "bn": [
                "পাতার পুষ্টি: ভোরে এনপিকে ১৯:১৯:১৯ (৫ গ্রাম/লিটার জল) এবং অনুখাদ্য স্প্রে করুন।",
                "জমির জল নিকাশি ব্যবস্থা উন্নত করুন এবং পচা গোবর সার বা ভার্মিকম্পোস্ট দিন।"
            ],
            "hi": [
                "पर्णीय पोषण: सुबह के समय एनपीके 19:19:19 (5 ग्राम/लीटर पानी) और सूक्ष्म पोषक तत्व छिड़कें।",
                "जल निकासी सुधारें और अच्छी सड़ी हुई गोबर खाद या वर्मीकम्पोस्ट डालें।"
            ]
        },
        "severe": {
            "en": [
                "Conduct a soil pH/nutrient test at your nearest Krishi Vigyan Kendra (KVK).",
                "Check roots for root-rot or nematodes; drench soil with Trichoderma bio-fungicide if roots look brown."
            ],
            "bn": [
                "নিকটস্থ কৃষি বিজ্ঞান কেন্দ্রে (KVK) মাটির pH ও পুষ্টি পরীক্ষা করান।",
                "শিকড় পচা বা নেমাটোড আছে কিনা দেখুন; শিকড় বাদামী হলে গোড়ায় ট্রাইকোডার্মা প্রয়োগ করুন।"
            ],
            "hi": [
                "नजदीकी कृषि विज्ञान केंद्र (KVK) में मिट्टी के pH और पोषक तत्वों की जांच कराएं।",
                "जड़ गलन की जांच करें; जड़ें भूरी दिखें तो मिट्टी में ट्राइकोडर्मा का उपयोग करें।"
            ]
        }
    }
}

VISUAL_LABELS = {
    "Healthy Foliage": {"en": "Healthy Foliage", "bn": "সুস্থ পাতা", "hi": "स्वस्थ पत्तियां"},
    "Powdery Mildew / White Mold": {"en": "Powdery Mildew / White Mold", "bn": "পাউডারি মিলডিউ / সাদা ছত্রাক", "hi": "पाउडरी मिल्ड्यू / सफेद फफूंद"},
    "Fungal Leaf Spot / Blight Lesions": {"en": "Fungal Leaf Spot / Blight Lesions", "bn": "ছত্রাকজনিত পাতার দাগ / ব্লাইট", "hi": "फंगल लीफ स्पॉट / झुलसा रोग"},
    "Chlorosis / Nutrient Deficiency": {"en": "Chlorosis / Nutrient Deficiency", "bn": "ক্লোরোসিস / পুষ্টির অভাব", "hi": "क्लोरोसिस / पोषक तत्वों की कमी"}
}

SEVERITY_LABELS = {
    "healthy": {"en": "Healthy", "bn": "সুস্থ", "hi": "स्वस्थ"},
    "mild": {"en": "Mild (<15%)", "bn": "হালকা (<১৫%)", "hi": "हल्का (<15%)"},
    "moderate": {"en": "Moderate (15–40%)", "bn": "মাঝারি (১৫–৪০%)", "hi": "मध्यम (15–40%)"},
    "severe": {"en": "Severe (>40%)", "bn": "গুরুতর (>৪০%)", "hi": "गंभीर (>40%)"}
}


def get_severity_tier(affected_pct, is_healthy):
    if is_healthy:
        return "healthy"
    if affected_pct < 15.0:
        return "mild"
    if affected_pct <= 40.0:
        return "moderate"
    return "severe"


def get_tiered_treatment(condition_text, is_healthy, severity_tier, lang="en"):
    lang = lang if lang in ("en", "bn", "hi") else "en"
    if is_healthy:
        return TREATMENT_DB["healthy"][lang]

    c = condition_text.lower()
    if any(k in c for k in ["blight", "spot", "rot", "scorch", "measles", "anthracnose"]):
        bucket = "blight_fungal"
    elif any(k in c for k in ["mildew", "rust", "mold", "powdery"]):
        bucket = "mildew_rust"
    elif "bacterial" in c or "greening" in c:
        bucket = "bacterial"
    elif any(k in c for k in ["mite", "spider", "pest", "insect", "aphid"]):
        bucket = "mites_pests"
    elif any(k in c for k in ["virus", "mosaic", "curl"]):
        bucket = "viral"
    else:
        bucket = "nutrient_yellowing"

    return TREATMENT_DB[bucket][severity_tier][lang]


def encode_image_to_base64(rgb_array):
    bgr = cv2.cvtColor(rgb_array, cv2.COLOR_RGB2BGR)
    _, buffer = cv2.imencode(".jpg", bgr, [int(cv2.IMWRITE_JPEG_QUALITY), 88])
    return "data:image/jpeg;base64," + base64.b64encode(buffer).decode("utf-8")


def segment_and_measure_leaf(pil_image):
    rgb = np.array(pil_image)
    bgr = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)

    plant_mask = cv2.inRange(hsv, np.array([8, 25, 20]), np.array([100, 255, 255]))
    kernel = np.ones((5, 5), np.uint8)
    plant_mask = cv2.morphologyEx(plant_mask, cv2.MORPH_OPEN, kernel)
    plant_mask = cv2.morphologyEx(plant_mask, cv2.MORPH_CLOSE, kernel)

    total_img_pixels = rgb.shape[0] * rgb.shape[1]
    if (cv2.countNonZero(plant_mask) / float(total_img_pixels)) < 0.05:
        return False, "no_leaf", None

    contours, _ = cv2.findContours(plant_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not contours:
        return False, "no_leaf", None

    largest_contour = max(contours, key=cv2.contourArea)
    if (cv2.contourArea(largest_contour) / float(total_img_pixels)) < 0.03:
        return False, "small_leaf", None

    exact_leaf_mask = np.zeros(plant_mask.shape, dtype=np.uint8)
    cv2.drawContours(exact_leaf_mask, [largest_contour], -1, 255, thickness=cv2.FILLED)
    leaf_area_pixels = max(1, cv2.countNonZero(exact_leaf_mask))

    necrotic_on_leaf = cv2.bitwise_and(cv2.inRange(hsv, np.array([8, 35, 20]), np.array([22, 255, 210])), exact_leaf_mask)
    yellow_on_leaf = cv2.bitwise_and(cv2.inRange(hsv, np.array([23, 40, 40]), np.array([34, 255, 255])), exact_leaf_mask)
    powdery_on_leaf = cv2.bitwise_and(cv2.inRange(hsv, np.array([0, 0, 185]), np.array([179, 45, 255])), exact_leaf_mask)

    necrotic_pct = (cv2.countNonZero(necrotic_on_leaf) / leaf_area_pixels) * 100.0
    yellow_pct = (cv2.countNonZero(yellow_on_leaf) / leaf_area_pixels) * 100.0
    powdery_pct = (cv2.countNonZero(powdery_on_leaf) / leaf_area_pixels) * 100.0

    combined_damage_mask = cv2.bitwise_or(cv2.bitwise_or(necrotic_on_leaf, yellow_on_leaf), powdery_on_leaf)
    affected_pct = round(min(100.0, (cv2.countNonZero(combined_damage_mask) / leaf_area_pixels) * 100.0), 1)

    if affected_pct < 6.0:
        visual_key = "Healthy Foliage"
    elif powdery_pct > max(necrotic_pct, yellow_pct) and powdery_pct > 5.0:
        visual_key = "Powdery Mildew / White Mold"
    elif necrotic_pct >= yellow_pct:
        visual_key = "Fungal Leaf Spot / Blight Lesions"
    else:
        visual_key = "Chlorosis / Nutrient Deficiency"

    x, y, w, h = cv2.boundingRect(largest_contour)
    pad_x, pad_y = int(w * 0.06), int(h * 0.06)
    x1, y1 = max(0, x - pad_x), max(0, y - pad_y)
    x2, y2 = min(rgb.shape[1], x + w + pad_x), min(rgb.shape[0], y + h + pad_y)

    proof_canvas = rgb.copy()
    red_layer = np.zeros_like(proof_canvas)
    red_layer[:, :] = (255, 45, 85)
    blended = cv2.addWeighted(proof_canvas, 0.45, red_layer, 0.55, 0)
    proof_canvas = np.where(combined_damage_mask[:, :, None] == 255, blended, proof_canvas)

    thickness = max(2, int(min(rgb.shape[0], rgb.shape[1]) * 0.006))
    cv2.drawContours(proof_canvas, [largest_contour], -1, (34, 197, 94), thickness)
    proof_b64 = encode_image_to_base64(proof_canvas[y1:y2, x1:x2])

    cropped_rgb = rgb[y1:y2, x1:x2]
    cropped_mask = exact_leaf_mask[y1:y2, x1:x2]
    neutral_bg = np.full_like(cropped_rgb, 128)
    clean_leaf = np.where(cropped_mask[:, :, None] == 255, cropped_rgb, neutral_bg)
    resized = cv2.resize(clean_leaf, (224, 224), interpolation=cv2.INTER_AREA)

    return True, "ok", {
        "image_224": resized,
        "affected_pct": affected_pct,
        "visual_key": visual_key,
        "proof_image": proof_b64
    }


def predict_with_tta(img_224):
    orig = img_224
    flipped = cv2.flip(img_224, 1)
    h, w, _ = img_224.shape
    crop = img_224[int(h * 0.08):int(h * 0.92), int(w * 0.08):int(w * 0.92)]
    zoomed = cv2.resize(crop, (224, 224), interpolation=cv2.INTER_AREA)

    batch = np.stack([orig, flipped, zoomed], axis=0)
    preds = model.predict(batch, verbose=0)
    avg_preds = np.mean(preds, axis=0)
    return int(np.argmax(avg_preds)), round(float(np.max(avg_preds) * 100), 2)


def format_label(raw_label):
    parts = raw_label.split("___")
    plant = parts[0].replace("_", " ").replace(",", "").strip()
    condition = parts[1].replace("_", " ").strip() if len(parts) > 1 else "Unknown"
    return plant, condition, ("healthy" in condition.lower())


@app.route("/")
def index():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.route("/predict", methods=["POST"])
def predict():
    lang = request.form.get("lang", "en")
    if lang not in ("en", "bn", "hi"):
        lang = "en"

    if "file" not in request.files:
        return jsonify({"status": "error", "error_code": "no_file"}), 400

    try:
        pil_img = Image.open(request.files["file"].stream).convert("RGB")
    except Exception:
        return jsonify({"status": "error", "error_code": "bad_image"}), 400

    is_leaf, code, metrics = segment_and_measure_leaf(pil_img)
    if not is_leaf:
        return jsonify({"status": "invalid_image", "error_code": code})

    idx, confidence = predict_with_tta(metrics["image_224"])
    affected_pct = metrics["affected_pct"]
    visual_key = metrics["visual_key"]
    visual_translated = VISUAL_LABELS[visual_key][lang]

    if confidence >= 60.0:
        plant, condition, is_healthy = format_label(class_names[idx])
        if is_healthy and affected_pct > 18.0:
            is_healthy = False
            condition_display = visual_translated
            bucket_key = visual_key
        else:
            condition_display = condition
            bucket_key = condition
        mode = "species_match"
    else:
        is_healthy = (visual_key == "Healthy Foliage")
        plant = {"en": "General Botanical Leaf", "bn": "সাধারণ উদ্ভিদ পাতা", "hi": "सामान्य वनस्पति पत्ता"}[lang]
        condition_display = visual_translated
        bucket_key = visual_key
        mode = "general_leaf"

    severity_tier = get_severity_tier(affected_pct, is_healthy)
    remedies = get_tiered_treatment(bucket_key, is_healthy, severity_tier, lang)

    return jsonify({
        "status": "success",
        "mode": mode,
        "plant": plant,
        "condition": condition_display,
        "is_healthy": is_healthy,
        "severity_tier": severity_tier,
        "severity_label": SEVERITY_LABELS[severity_tier][lang],
        "confidence": confidence,
        "affected_pct": affected_pct,
        "proof_image": metrics["proof_image"],
        "remedies": remedies
    })


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000) 