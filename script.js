const UI_TEXT = {
    en: {
        subtitle: "Plant Disease Detection System",
        uploadHeading: "1. Upload Leaf Image",
        resultHeading: "2. Diagnosis Report",
        dropTitle: "Click here to choose a leaf image",
        dropSub: "Select a clear photo of a single leaf (JPG, PNG).",
        selectBtn: "Select an Image First",
        readyBtn: "Analyze Leaf",
        scanningBtn: "Analyzing...",
        againBtn: "Analyze Again",
        loading: "Processing leaf image, please wait...",
        idleDesc: "Upload a leaf photo and click Analyze to see the disease name, affected area percentage, and treatment steps.",
        healthyBadge: "Healthy",
        diseaseBadge: "Disease Detected",
        plantLabel: "Plant / Crop:",
        condLabel: "Condition:",
        sevLabel: "Severity:",
        areaLabel: "Affected Area:",
        proofTitle: "Leaf Segmentation Proof (Green: Leaf, Red: Affected)",
        remedyTitle: "Recommended Treatment & Dosage:",
        invalidTitle: "Invalid Image",
        errNoLeaf: "No plant leaf detected. Please upload a clear leaf photo.",
        errSmallLeaf: "Leaf is too small. Please upload a closer photo.",
        errServer: "Server not responding. Make sure python app.py is running.",
        rainWarn: "Weather Alert: Rain expected in the next 6 hours. Avoid spraying right now.",
        weatherOk: "Weather Status: Clear for the next 6 hours. Safe for spraying."
    },
    bn: {
        subtitle: "উদ্ভিদের রোগ নির্ণয় ব্যবস্থা",
        uploadHeading: "১. পাতার ছবি আপলোড করুন",
        resultHeading: "২. রোগ নির্ণয়ের রিপোর্ট",
        dropTitle: "পাতার ছবি নির্বাচন করতে এখানে ক্লিক করুন",
        dropSub: "একটি পাতার স্পষ্ট ছবি দিন (JPG, PNG)।",
        selectBtn: "প্রথমে একটি ছবি নির্বাচন করুন",
        readyBtn: "পাতা পরীক্ষা করুন",
        scanningBtn: "বিশ্লেষণ হচ্ছে...",
        againBtn: "আবার পরীক্ষা করুন",
        loading: "পাতার ছবি বিশ্লেষণ হচ্ছে, অনুগ্রহ করে অপেক্ষা করুন...",
        idleDesc: "রোগের নাম, আক্রান্ত অংশের পরিমাণ এবং প্রতিকার জানতে বাম দিকে পাতার ছবি আপলোড করুন।",
        healthyBadge: "সুস্থ পাতা",
        diseaseBadge: "রোগ শনাক্ত হয়েছে",
        plantLabel: "গাছ / ফসল:",
        condLabel: "অবস্থা:",
        sevLabel: "তীব্রতা:",
        areaLabel: "আক্রান্ত অংশ:",
        proofTitle: "সেগমেন্টেশন প্রমাণ (সবুজ: পাতা, লাল: আক্রান্ত অংশ)",
        remedyTitle: "প্রতিকার ও স্প্রে করার মাত্রা:",
        invalidTitle: "সঠিক ছবি নয়",
        errNoLeaf: "কোনো গাছের পাতা পাওয়া যায়নি। অনুগ্রহ করে স্পষ্ট পাতার ছবি দিন।",
        errSmallLeaf: "ছবিতে পাতাটি খুব ছোট। কাছ থেকে ছবি তুলে দিন।",
        errServer: "সার্ভারের সাথে সংযোগ হচ্ছে না। python app.py চালু আছে কিনা দেখুন।",
        rainWarn: "আবহাওয়া সতর্কতা: আগামী ৬ ঘণ্টায় বৃষ্টির সম্ভাবনা। এখন স্প্রে করবেন না।",
        weatherOk: "আবহাওয়া: আগামী ৬ ঘণ্টা পরিষ্কার থাকবে। স্প্রে করার জন্য উপযুক্ত।"
    },
    hi: {
        subtitle: "पौधों के रोग की पहचान प्रणाली",
        uploadHeading: "1. पत्ते की फोटो अपलोड करें",
        resultHeading: "2. जांच रिपोर्ट",
        dropTitle: "पत्ते की फोटो चुनने के लिए यहाँ क्लिक करें",
        dropSub: "एक पत्ते की साफ फोटो चुनें (JPG, PNG)।",
        selectBtn: "पहले एक फोटो चुनें",
        readyBtn: "पत्ते की जांच करें",
        scanningBtn: "जांच हो रही है...",
        againBtn: "फिर से जांचें",
        loading: "पत्ते की फोटो की जांच हो रही है, कृपया प्रतीक्षा करें...",
        idleDesc: "रोग का नाम, प्रभावित क्षेत्र और उपचार देखने के लिए पत्ते की फोटो अपलोड करें।",
        healthyBadge: "स्वस्थ पत्ता",
        diseaseBadge: "रोग की पहचान हुई",
        plantLabel: "पौधा / फसल:",
        condLabel: "स्थिति:",
        sevLabel: "गंभीरता:",
        areaLabel: "प्रभावित क्षेत्र:",
        proofTitle: "सेगमेंटेशन प्रमाण (हरा: पत्ता, लाल: प्रभावित भाग)",
        remedyTitle: "अनुशंसित उपचार और मात्रा:",
        invalidTitle: "अमान्य फोटो",
        errNoLeaf: "कोई पत्ता नहीं मिला। कृपया पत्ते की साफ फोटो अपलोड करें।",
        errSmallLeaf: "पत्ता बहुत छोटा है। पास से फोटो लेकर अपलोड करें।",
        errServer: "सर्वर से संपर्क नहीं हो रहा है। जांचें कि python app.py चल रहा है।",
        rainWarn: "मौसम चेतावनी: अगले 6 घंटों में बारिश की संभावना है। अभी छिड़काव न करें।",
        weatherOk: "मौसम: अगले 6 घंटे साफ रहेगा। छिड़काव के लिए सुरक्षित समय।"
    }
};

let currentLang = "en";
let selectedFile = null;
let lastResultData = null;
let rainExpected = null;

const langBtns = document.querySelectorAll(".lang-btn");
const weatherBanner = document.getElementById("weatherBanner");
const dropZone = document.getElementById("dropZone");
const imageInput = document.getElementById("imageInput");
const uploadPrompt = document.getElementById("uploadPrompt");
const previewWrapper = document.getElementById("previewWrapper");
const previewImg = document.getElementById("previewImg");
const clearBtn = document.getElementById("clearBtn");
const analyzeBtn = document.getElementById("analyzeBtn");
const btnText = document.getElementById("btnText");
const loadingText = document.getElementById("loadingText");
const idleState = document.getElementById("idleState");
const resultPanel = document.getElementById("resultPanel");

// Check local 6-hour rain forecast
if (navigator.geolocation) {
    navigator.geolocation.getCurrentPosition(async (pos) => {
        try {
            const { latitude, longitude } = pos.coords;
            const res = await fetch(`https://api.open-meteo.com/v1/forecast?latitude=${latitude}&longitude=${longitude}&hourly=precipitation_probability&forecast_days=1`);
            const wData = await res.json();
            const hour = new Date().getHours();
            const next6 = (wData.hourly?.precipitation_probability || []).slice(hour, hour + 6);
            rainExpected = next6.length ? Math.max(...next6) >= 40 : false;
            renderWeather();
        } catch (e) {}
    }, () => {});
}

function renderWeather() {
    if (rainExpected === null) return;
    const t = UI_TEXT[currentLang];
    weatherBanner.style.display = "block";
    weatherBanner.className = rainExpected ? "weather-box weather-rain" : "weather-box weather-ok";
    weatherBanner.textContent = rainExpected ? t.rainWarn : t.weatherOk;
}

// Language switcher
langBtns.forEach(btn => {
    btn.addEventListener("click", () => {
        langBtns.forEach(b => b.classList.remove("active"));
        btn.classList.add("active");
        currentLang = btn.dataset.lang;
        applyLanguage();
        renderWeather();
        if (selectedFile && lastResultData) runAnalysis();
    });
});

function applyLanguage() {
    const t = UI_TEXT[currentLang];
    document.getElementById("subtitleText").textContent = t.subtitle;
    document.getElementById("uploadHeading").textContent = t.uploadHeading;
    document.getElementById("resultHeading").textContent = t.resultHeading;
    document.getElementById("dropTitle").textContent = t.dropTitle;
    document.getElementById("dropSub").textContent = t.dropSub;
    document.getElementById("idleDesc").textContent = t.idleDesc;
    loadingText.textContent = t.loading;

    if (!selectedFile) btnText.textContent = t.selectBtn;
    else if (lastResultData) btnText.textContent = t.againBtn;
    else btnText.textContent = t.readyBtn;
}

dropZone.addEventListener("click", (e) => {
    if (e.target !== clearBtn) imageInput.click();
});

imageInput.addEventListener("change", () => {
    if (imageInput.files.length) handleFile(imageInput.files[0]);
});

clearBtn.addEventListener("click", (e) => {
    e.stopPropagation();
    selectedFile = null;
    lastResultData = null;
    imageInput.value = "";
    previewWrapper.style.display = "none";
    uploadPrompt.style.display = "block";
    resultPanel.style.display = "none";
    idleState.style.display = "block";
    analyzeBtn.disabled = true;
    btnText.textContent = UI_TEXT[currentLang].selectBtn;
});

function handleFile(file) {
    if (!file.type.startsWith("image/")) return;
    selectedFile = file;
    lastResultData = null;
    previewImg.src = URL.createObjectURL(file);
    uploadPrompt.style.display = "none";
    previewWrapper.style.display = "block";
    resultPanel.style.display = "none";
    idleState.style.display = "block";
    analyzeBtn.disabled = false;
    btnText.textContent = UI_TEXT[currentLang].readyBtn;
}

analyzeBtn.addEventListener("click", runAnalysis);

async function runAnalysis() {
    if (!selectedFile) return;
    const t = UI_TEXT[currentLang];

    analyzeBtn.disabled = true;
    btnText.textContent = t.scanningBtn;
    loadingText.style.display = "block";

    const formData = new FormData();
    formData.append("file", selectedFile);
    formData.append("lang", currentLang);

    try {
        const response = await fetch("http://127.0.0.1:5000/predict", {
            method: "POST",
            body: formData
        });
        const data = await response.json();
        lastResultData = data;
        renderResult(data);
    } catch (err) {
        renderResult({ status: "error", error_code: "server" });
    } finally {
        loadingText.style.display = "none";
        analyzeBtn.disabled = false;
        btnText.textContent = UI_TEXT[currentLang].againBtn;
    }
}

function renderResult(data) {
    const t = UI_TEXT[currentLang];
    idleState.style.display = "none";
    resultPanel.style.display = "block";

    if (data.status === "invalid_image" || data.status === "error") {
        let msg = t.errNoLeaf;
        if (data.error_code === "small_leaf") msg = t.errSmallLeaf;
        if (data.error_code === "server") msg = t.errServer;

        resultPanel.innerHTML = `
            <div class="alert-box">
                <strong>${t.invalidTitle}:</strong> ${msg}
            </div>
        `;
        return;
    }

    const badgeClass = data.is_healthy ? "badge-green" : "badge-red";
    const badgeText = data.is_healthy ? t.healthyBadge : t.diseaseBadge;
    const remediesHTML = (data.remedies || []).map(r => `<li>${r}</li>`).join("");

    const proofHTML = data.proof_image ? `
        <div class="proof-section">
            <p class="proof-label">${t.proofTitle}</p>
            <img src="${data.proof_image}" alt="Segmentation Proof" class="proof-img">
        </div>
    ` : "";

    resultPanel.innerHTML = `
        <div class="status-row">
            <span class="badge ${badgeClass}">${badgeText}</span>
            <span class="conf-text">Confidence: ${data.confidence}%</span>
        </div>

        <table class="result-table">
            <tr><td>${t.plantLabel}</td><td><strong>${data.plant}</strong></td></tr>
            <tr><td>${t.condLabel}</td><td><strong>${data.condition}</strong></td></tr>
            <tr><td>${t.sevLabel}</td><td><strong>${data.severity_label}</strong></td></tr>
            <tr><td>${t.areaLabel}</td><td><strong>${data.affected_pct}%</strong></td></tr>
        </table>

        <div class="bar-bg">
            <div class="bar-fill ${data.is_healthy ? 'fill-green' : 'fill-red'}" style="width: ${Math.max(5, data.affected_pct)}%"></div>
        </div>

        ${proofHTML}

        <div class="remedy-section">
            <h4>${t.remedyTitle}</h4>
            <ul>${remediesHTML}</ul>
        </div>
    `;
}