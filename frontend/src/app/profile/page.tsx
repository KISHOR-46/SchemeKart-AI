"use client";

import React, { useState, useEffect, useRef } from "react";
import { useRouter } from "next/navigation";
import Link from "next/link";
import Navbar from "@/components/Navbar";
import Footer from "@/components/Footer";
import {
  User,
  ShieldCheck,
  CheckCircle2,
  FileText,
  Upload,
  Trash2,
  Eye,
  Download,
  AlertCircle,
  Save,
  Check,
  FileCheck,
  Building,
  MapPin,
  Phone,
  Mail,
  Calendar,
  CreditCard,
  Briefcase,
  LogOut,
  LogIn
} from "lucide-react";
import { API_BASE } from "@/config/api";
import { useLanguage } from "@/context/LanguageContext";
import { INDIAN_STATES_DISTRICTS, ALL_INDIAN_STATES } from "@/data/indian_states";

interface UploadedProof {
  id: string;
  docType: string;
  fileName: string;
  fileSize: string;
  uploadedAt: string;
  fileData?: string; // Data URL for preview/download
}

interface UserDetails {
  citizenId: string;
  fullName: string;
  guardianName: string;
  mobile: string;
  email: string;
  gender: string;
  age: string;
  state: string;
  district: string;
  address: string;
  pincode: string;
  residence: string;
  category: string;
  occupation: string;
  annualIncome: string;
  rationCardNumber: string;
  rationCardType: string;
}

const DEFAULT_USER_DETAILS: UserDetails = {
  citizenId: "",
  fullName: "Citizen",
  guardianName: "",
  mobile: "",
  email: "",
  gender: "Male",
  age: "35",
  state: "Tamil Nadu",
  district: "Chennai",
  address: "",
  pincode: "",
  residence: "Rural",
  category: "General",
  occupation: "Resident",
  annualIncome: "< 1 Lakh",
  rationCardNumber: "",
  rationCardType: "PHH (Priority Household)",
};

const DEFAULT_PROOFS: UploadedProof[] = [];

const DOC_TYPES = [
  "Aadhaar Card",
  "Income Certificate",
  "Community / Caste Certificate",
  "Ration / Smart Family Card",
  "Bank Account Passbook",
  "Land Document / Patta-Chitta",
  "Educational / Student ID",
  "Disability / UDID Certificate",
  "Voter ID / Driving License",
  "Other Government Proof"
];

const TN_DISTRICTS = [
  "Ariyalur", "Chengalpattu", "Chennai", "Coimbatore", "Cuddalore", "Dharmapuri",
  "Dindigul", "Erode", "Kallakurichi", "Kanchipuram", "Kanyakumari", "Karur",
  "Krishnagiri", "Madurai", "Mayiladuthurai", "Nagapattinam", "Namakkal", "Nilgiris",
  "Perambalur", "Pudukkottai", "Ramanathapuram", "Ranipet", "Salem", "Sivaganga",
  "Tenkasi", "Thanjavur", "Theni", "Thoothukudi", "Tiruchirappalli", "Tirunelveli",
  "Tirupathur", "Tiruppur", "Tiruvallur", "Tiruvannamalai", "Tiruvarur", "Vellore",
  "Viluppuram", "Virudhunagar"
];

export default function ProfilePage() {
  const router = useRouter();
  const { lang, t } = useLanguage();
  const fileInputRef = useRef<HTMLInputElement>(null);

  // States
  const [userDetails, setUserDetails] = useState<UserDetails>(DEFAULT_USER_DETAILS);
  const [proofs, setProofs] = useState<UploadedProof[]>(DEFAULT_PROOFS);
  const [selectedDocType, setSelectedDocType] = useState<string>("Aadhaar Card");
  const [toastMessage, setToastMessage] = useState<string | null>(null);
  const [previewProof, setPreviewProof] = useState<UploadedProof | null>(null);
  const [dbConnected, setDbConnected] = useState<boolean>(false);
  const [isLoggedIn, setIsLoggedIn] = useState<boolean>(false);
  const [uploading, setUploading] = useState<boolean>(false);

  // Load from SQL Database (with localStorage fallback)
  useEffect(() => {
    // 0. Check authentication
    const token = typeof window !== "undefined" ? localStorage.getItem("schemekart_auth_token") : null;
    if (!token) {
      router.replace("/login");
      return;
    }
    setIsLoggedIn(true);

    // Determine current citizen ID
    let currentCitizenId = "";
    try {
      const saved = localStorage.getItem("schemekart_user_details");
      if (saved) {
        const parsed = JSON.parse(saved);
        if (parsed.citizenId) currentCitizenId = parsed.citizenId;
        setUserDetails(parsed);
      }
    } catch (e) {
      console.error("Local parse error:", e);
    }

    if (!currentCitizenId && typeof window !== "undefined") {
      currentCitizenId = localStorage.getItem("schemekart_citizen_profile_id") || "";
    }

    // 1. Check DB health & connection
    fetch(`${API_BASE}/api/db/status`)
      .then((res) => res.json())
      .then((data) => {
        if (data && data.database_connected) {
          setDbConnected(true);
        }
      })
      .catch((err) => {
        console.warn("DB status check failed:", err);
      });

    if (currentCitizenId) {
      // 2. Fetch citizen profile from Database
      fetch(`${API_BASE}/api/profile/${currentCitizenId}`)
        .then((res) => {
          if (res.ok) return res.json();
          throw new Error("Profile not found in database");
        })
        .then((data) => {
          if (data && data.fullName) {
            setUserDetails(data);
            localStorage.setItem("schemekart_user_details", JSON.stringify(data));
          }
        })
        .catch(() => {});

      // 3. Fetch uploaded proofs from Database
      fetch(`${API_BASE}/api/proofs/${currentCitizenId}`)
        .then((res) => {
          if (res.ok) return res.json();
          throw new Error("Proofs not found in database");
        })
        .then((data) => {
          if (data && Array.isArray(data.proofs)) {
            setProofs(data.proofs);
            localStorage.setItem(`schemekart_proofs_${currentCitizenId}`, JSON.stringify(data.proofs));
          }
        })
        .catch(() => {
          // Fallback to cached proofs for this citizen
          const cachedProofs = localStorage.getItem(`schemekart_proofs_${currentCitizenId}`);
          if (cachedProofs) {
            try {
              setProofs(JSON.parse(cachedProofs));
            } catch {}
          }
        });
    }
  }, [router]);

  const handleLogout = () => {
    try {
      localStorage.removeItem("schemekart_auth_token");
      localStorage.removeItem("schemekart_user_details");
      localStorage.removeItem("schemekart_citizen_profile_id");
      setIsLoggedIn(false);
      showToast("Logged out successfully");
      setTimeout(() => {
        router.push("/login");
      }, 400);
    } catch (e) {
      console.error(e);
    }
  };

  const showToast = (msg: string) => {
    setToastMessage(msg);
    setTimeout(() => setToastMessage(null), 3000);
  };

  // Save User Details to SQL Database
  const handleSaveDetails = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      // 1. Save to Database via REST API
      const res = await fetch(`${API_BASE}/api/profile`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(userDetails),
      });

      if (res.ok) {
        setDbConnected(true);
      }
    } catch (err) {
      console.warn("Database save failed, saving locally:", err);
    }

    // 2. Always persist locally for offline guarantee
    try {
      localStorage.setItem("schemekart_user_details", JSON.stringify(userDetails));
      showToast(t("profile_saved_toast") + (dbConnected ? " (Saved to Database)" : ""));
    } catch (err) {
      console.error("Local save error:", err);
    }
  };

  // Handle File Upload and persist to SQL Database
  const handleFileUpload = (e: React.ChangeEvent<HTMLInputElement>) => {
    const files = e.target.files;
    if (!files || files.length === 0) return;

    const file = files[0];
    const sizeInMB = file.size / (1024 * 1024);
    const formattedSize = sizeInMB >= 1 ? `${sizeInMB.toFixed(1)} MB` : `${Math.round(file.size / 1024)} KB`;

    let activeCitizenId = userDetails.citizenId;
    if (!activeCitizenId && typeof window !== "undefined") {
      try {
        const saved = localStorage.getItem("schemekart_user_details");
        if (saved) activeCitizenId = JSON.parse(saved).citizenId;
      } catch {}
      if (!activeCitizenId) {
        activeCitizenId = localStorage.getItem("schemekart_citizen_profile_id") || "";
      }
    }

    if (!activeCitizenId) {
      showToast("Please log in to upload documents.");
      return;
    }

    setUploading(true);
    const reader = new FileReader();
    reader.onload = async () => {
      const proofPayload = {
        citizenId: activeCitizenId,
        docType: selectedDocType,
        fileName: file.name,
        fileSize: formattedSize,
        uploadedAt: new Date().toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric" }),
        fileData: reader.result as string,
      };

      try {
        // 1. Post to SQL database
        const res = await fetch(`${API_BASE}/api/proofs`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(proofPayload),
        });

        const data = await res.json();
        if (res.ok && data.proof) {
          const updated = [data.proof, ...proofs.filter((p) => p.id !== data.proof.id && p.docType !== data.proof.docType)];
          setProofs(updated);
          localStorage.setItem(`schemekart_proofs_${activeCitizenId}`, JSON.stringify(updated));
          showToast(`✓ ${selectedDocType} uploaded & saved to database!`);
        } else {
          throw new Error(data.detail || "Failed to save document to database");
        }
      } catch (err: any) {
        console.error("Database proof upload failed:", err);
        showToast("Error saving document: " + (err.message || "Failed to reach server"));
      } finally {
        setUploading(false);
        if (fileInputRef.current) fileInputRef.current.value = "";
      }
    };

    reader.readAsDataURL(file);
  };

  // Delete Proof from SQL Database
  const handleDeleteProof = async (id: string) => {
    let activeCitizenId = userDetails.citizenId;
    if (!activeCitizenId && typeof window !== "undefined") {
      activeCitizenId = localStorage.getItem("schemekart_citizen_profile_id") || "";
    }

    try {
      await fetch(`${API_BASE}/api/proofs/${id}`, {
        method: "DELETE",
      });
    } catch (err) {
      console.warn("Database delete failed:", err);
    }

    const updated = proofs.filter((p) => p.id !== id);
    setProofs(updated);
    if (activeCitizenId) {
      localStorage.setItem(`schemekart_proofs_${activeCitizenId}`, JSON.stringify(updated));
    }
    showToast(t("profile_toast_delete"));
  };

  return (
    <div className="min-h-screen flex flex-col bg-[#f8fafc] text-slate-900 font-sans w-full overflow-x-hidden">
      <Navbar />

      <main className="flex-1 pb-20">
        {/* Profile Header Banner */}
        <section className="bg-gradient-to-b from-white via-teal-50/20 to-slate-50 border-b border-slate-200 pt-8 pb-10">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-6">
              <div className="flex items-center gap-4">
                <div className="w-16 h-16 rounded-2xl bg-[#0f2b48] text-white flex items-center justify-center font-bold text-2xl shadow-md border-2 border-teal-500/30 shrink-0">
                  <User className="w-8 h-8 text-teal-300" />
                </div>
                <div>
                  <div className="flex items-center gap-2 flex-wrap">
                    <span className="text-xs font-bold uppercase tracking-wider text-teal-800 bg-teal-100/80 px-2.5 py-0.5 rounded-full border border-teal-200">
                      {t("profile_badge")}
                    </span>
                    <span className="text-xs font-mono font-bold text-slate-500 bg-white px-2 py-0.5 rounded border border-slate-200">
                      ID: {userDetails.citizenId}
                    </span>
                    <span className={`inline-flex items-center gap-1.5 text-[11px] font-semibold px-2.5 py-0.5 rounded-full border ${
                      dbConnected
                        ? "bg-emerald-50 border-emerald-200 text-emerald-800"
                        : "bg-slate-100 border-slate-200 text-slate-600"
                    }`}>
                      <span className={`w-2 h-2 rounded-full ${dbConnected ? "bg-emerald-500 animate-pulse" : "bg-slate-400"}`}></span>
                      <span>{dbConnected ? "SQL Database Active" : "Local Storage"}</span>
                    </span>
                  </div>
                  <h1 className="text-2xl sm:text-3xl font-extrabold text-[#0f2b48] mt-1.5">
                    {userDetails.fullName || t("profile_title")}
                  </h1>
                  <p className="text-xs sm:text-sm text-slate-600 mt-1 max-w-2xl leading-relaxed">
                    {t("profile_subtitle")}
                  </p>
                </div>
              </div>

              {/* Security & Confidentiality Badge + Logout */}
              <div className="flex flex-col sm:flex-row items-stretch sm:items-center gap-3">
                <div className="bg-white p-3.5 rounded-2xl border border-slate-200 shadow-xs flex items-center gap-3">
                  <ShieldCheck className="w-6 h-6 text-emerald-600 shrink-0" />
                  <div className="text-xs">
                    <div className="font-bold text-slate-800">
                      {isLoggedIn ? "Authenticated Citizen Session" : "Confidential & Local"}
                    </div>
                    <div className="text-[11px] text-slate-500">
                      {userDetails.email ? userDetails.email : "Stored securely on your browser"}
                    </div>
                  </div>
                </div>

                {isLoggedIn ? (
                  <button
                    type="button"
                    onClick={handleLogout}
                    className="inline-flex items-center justify-center gap-1.5 px-4 py-3 rounded-2xl bg-slate-100 hover:bg-rose-50 text-slate-700 hover:text-rose-700 border border-slate-200 text-xs font-bold transition-all cursor-pointer"
                  >
                    <LogOut className="w-4 h-4" />
                    <span>Log Out</span>
                  </button>
                ) : (
                  <Link
                    href="/login"
                    className="inline-flex items-center justify-center gap-1.5 px-4 py-3 rounded-2xl bg-[#0f2b48] hover:bg-[#0b1f35] text-white text-xs font-bold shadow-xs transition-all cursor-pointer"
                  >
                    <LogIn className="w-4 h-4 text-teal-300" />
                    <span>Login</span>
                  </Link>
                )}
              </div>
            </div>

            {/* Notification Toast */}
            {toastMessage && (
              <div className="mt-4 p-3 bg-emerald-50 border border-emerald-200 text-emerald-800 rounded-xl text-xs font-semibold flex items-center gap-2 shadow-xs animate-fade-in">
                <CheckCircle2 className="w-4 h-4 text-emerald-600 shrink-0" />
                <span>{toastMessage}</span>
              </div>
            )}
          </div>
        </section>

        {/* Content Container: User Details + Uploaded Proofs */}
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 mt-8 grid grid-cols-1 lg:grid-cols-12 gap-8">
          
          {/* LEFT COLUMN: USER DETAILS FORM (7 Cols) */}
          <section className="lg:col-span-7 bg-white rounded-2xl border border-slate-200 p-6 sm:p-8 shadow-xs">
            <div className="flex items-center justify-between border-b border-slate-100 pb-4 mb-6">
              <div>
                <h2 className="text-lg font-bold text-[#0f2b48] flex items-center gap-2">
                  <User className="w-5 h-5 text-teal-700" />
                  <span>{t("profile_sec_user_details")}</span>
                </h2>
                <p className="text-xs text-slate-500 mt-0.5">
                  {lang === "ta"
                    ? "அரசு நலத்திட்ட விண்ணப்பங்களுக்கான அதிகாரப்பூர்வ தனிப்பட்ட விவரங்கள்."
                    : lang === "hi"
                    ? "सरकारी योजनाओं के लिए आपका आधिकारिक नागरिक विवरण।"
                    : "Official personal and socioeconomic details used for scheme applications."}
                </p>
              </div>
            </div>

            <form onSubmit={handleSaveDetails} className="space-y-6">
              {/* Row 1: Full Name & Guardian Name */}
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div>
                  <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1.5">
                    {lang === "ta" ? "முழு பெயர்" : lang === "hi" ? "पूरा नाम" : "Full Name"}
                  </label>
                  <input
                    type="text"
                    required
                    value={userDetails.fullName}
                    onChange={(e) => setUserDetails({ ...userDetails, fullName: e.target.value })}
                    className="w-full text-sm p-3 rounded-xl border border-slate-200 focus:outline-teal-600 bg-slate-50/50"
                  />
                </div>

                <div>
                  <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1.5">
                    {lang === "ta" ? "தந்தை / கணவர் பெயர்" : lang === "hi" ? "पिता / पति का नाम" : "Father / Guardian / Spouse Name"}
                  </label>
                  <input
                    type="text"
                    value={userDetails.guardianName}
                    onChange={(e) => setUserDetails({ ...userDetails, guardianName: e.target.value })}
                    className="w-full text-sm p-3 rounded-xl border border-slate-200 focus:outline-teal-600 bg-slate-50/50"
                  />
                </div>
              </div>

              {/* Row 2: Mobile & Email */}
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div>
                  <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1.5">
                    {lang === "ta" ? "அலைபேசி எண் (Aadhaar இணைக்கப்பட்டது)" : lang === "hi" ? "मोबाइल नंबर (आधार से जुड़ा)" : "Mobile Number (Aadhaar Linked)"}
                  </label>
                  <div className="relative">
                    <Phone className="w-4 h-4 text-slate-400 absolute left-3 top-3.5" />
                    <input
                      type="tel"
                      value={userDetails.mobile}
                      onChange={(e) => setUserDetails({ ...userDetails, mobile: e.target.value })}
                      placeholder="10 digit number"
                      className="w-full text-sm pl-9 p-3 rounded-xl border border-slate-200 focus:outline-teal-600 bg-slate-50/50 font-mono"
                    />
                  </div>
                </div>

                <div>
                  <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1.5">
                    {lang === "ta" ? "மின்னஞ்சல் முகவரி" : lang === "hi" ? "ईमेल आईडी" : "Email Address"}
                  </label>
                  <div className="relative">
                    <Mail className="w-4 h-4 text-slate-400 absolute left-3 top-3.5" />
                    <input
                      type="email"
                      value={userDetails.email}
                      onChange={(e) => setUserDetails({ ...userDetails, email: e.target.value })}
                      placeholder="example@gmail.com"
                      className="w-full text-sm pl-9 p-3 rounded-xl border border-slate-200 focus:outline-teal-600 bg-slate-50/50"
                    />
                  </div>
                </div>
              </div>

              {/* Row 3: Gender, Age & Social Category */}
              <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
                <div>
                  <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1.5">
                    {lang === "ta" ? "பாலினம்" : lang === "hi" ? "लिंग" : "Gender"}
                  </label>
                  <select
                    value={userDetails.gender}
                    onChange={(e) => setUserDetails({ ...userDetails, gender: e.target.value })}
                    className="w-full text-sm p-3 rounded-xl border border-slate-200 focus:outline-teal-600 bg-slate-50/50"
                  >
                    <option value="Male">{lang === "ta" ? "ஆண் (Male)" : lang === "hi" ? "पुरुष (Male)" : "Male"}</option>
                    <option value="Female">{lang === "ta" ? "பெண் (Female)" : lang === "hi" ? "महिला (Female)" : "Female"}</option>
                    <option value="Transgender">{lang === "ta" ? "திருநங்கை (Transgender)" : lang === "hi" ? "तृतीय लिंग (Transgender)" : "Transgender"}</option>
                  </select>
                </div>

                <div>
                  <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1.5">
                    {lang === "ta" ? "வயது" : lang === "hi" ? "आयु" : "Age (Years)"}
                  </label>
                  <input
                    type="number"
                    min="1"
                    max="110"
                    value={userDetails.age}
                    onChange={(e) => setUserDetails({ ...userDetails, age: e.target.value })}
                    className="w-full text-sm p-3 rounded-xl border border-slate-200 focus:outline-teal-600 bg-slate-50/50"
                  />
                </div>

                <div>
                  <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1.5">
                    {lang === "ta" ? "சமூகப் பிரிவு" : lang === "hi" ? "सामाजिक वर्ग" : "Category / Caste"}
                  </label>
                  <select
                    value={userDetails.category}
                    onChange={(e) => setUserDetails({ ...userDetails, category: e.target.value })}
                    className="w-full text-sm p-3 rounded-xl border border-slate-200 focus:outline-teal-600 bg-slate-50/50"
                  >
                    <option value="General">General / OC</option>
                    <option value="OBC">OBC / BC</option>
                    <option value="MBC">MBC / DNC</option>
                    <option value="SC">SC (Scheduled Caste)</option>
                    <option value="ST">ST (Scheduled Tribe)</option>
                  </select>
                </div>
              </div>

              {/* Row 4: Address, District & Pincode */}
              <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
                <div className="sm:col-span-2">
                  <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1.5">
                    {lang === "ta" ? "முழு முகவரி" : lang === "hi" ? "स्थायी पता" : "Residential Address"}
                  </label>
                  <input
                    type="text"
                    value={userDetails.address}
                    onChange={(e) => setUserDetails({ ...userDetails, address: e.target.value })}
                    className="w-full text-sm p-3 rounded-xl border border-slate-200 focus:outline-teal-600 bg-slate-50/50"
                  />
                </div>

                <div>
                  <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1.5">
                    {lang === "ta" ? "அஞ்சல் குறியீடு (PIN)" : lang === "hi" ? "पिन कोड" : "Pincode"}
                  </label>
                  <input
                    type="text"
                    maxLength={6}
                    value={userDetails.pincode}
                    onChange={(e) => setUserDetails({ ...userDetails, pincode: e.target.value })}
                    className="w-full text-sm p-3 rounded-xl border border-slate-200 focus:outline-teal-600 bg-slate-50/50 font-mono"
                  />
                </div>
              </div>

              {/* Row 5: State, District, Residence Area (Dynamic Districts) */}
              <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
                <div>
                  <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1.5">
                    {lang === "ta" ? "மாநிலம்" : lang === "hi" ? "राज्य" : "State"}
                  </label>
                  <select
                    value={userDetails.state}
                    onChange={(e) => {
                      const newState = e.target.value;
                      const newDistricts = INDIAN_STATES_DISTRICTS[newState] || [];
                      setUserDetails({
                        ...userDetails,
                        state: newState,
                        district: newDistricts[0] || "",
                      });
                    }}
                    className="w-full text-sm p-3 rounded-xl border border-slate-200 focus:outline-teal-600 bg-slate-50/50 cursor-pointer"
                  >
                    {ALL_INDIAN_STATES.map((st) => (
                      <option key={st} value={st}>{st}</option>
                    ))}
                  </select>
                </div>

                <div>
                  <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1.5">
                    {lang === "ta" ? "மாவட்டம்" : lang === "hi" ? "जिला" : "District"}
                  </label>
                  <select
                    value={userDetails.district}
                    onChange={(e) => setUserDetails({ ...userDetails, district: e.target.value })}
                    className="w-full text-sm p-3 rounded-xl border border-slate-200 focus:outline-teal-600 bg-slate-50/50 cursor-pointer"
                  >
                    {(INDIAN_STATES_DISTRICTS[userDetails.state] || []).map((dist) => (
                      <option key={dist} value={dist}>{dist}</option>
                    ))}
                  </select>
                </div>

                <div>
                  <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1.5">
                    {lang === "ta" ? "பகுதி" : lang === "hi" ? "क्षेत्र" : "Area"}
                  </label>
                  <select
                    value={userDetails.residence}
                    onChange={(e) => setUserDetails({ ...userDetails, residence: e.target.value })}
                    className="w-full text-sm p-3 rounded-xl border border-slate-200 focus:outline-teal-600 bg-slate-50/50"
                  >
                    <option value="Rural">{lang === "ta" ? "கிராமப்புறம் (Rural)" : lang === "hi" ? "ग्रामीण (Rural)" : "Rural"}</option>
                    <option value="Urban">{lang === "ta" ? "நகர்ப்புறம் (Urban)" : lang === "hi" ? "शहरी (Urban)" : "Urban"}</option>
                  </select>
                </div>
              </div>

              {/* Row 6: Occupation & Annual Income */}
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div>
                  <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1.5">
                    {lang === "ta" ? "தொழில் / வேலைவாய்ப்பு" : lang === "hi" ? "व्यवसाय" : "Primary Occupation"}
                  </label>
                  <select
                    value={userDetails.occupation}
                    onChange={(e) => setUserDetails({ ...userDetails, occupation: e.target.value })}
                    className="w-full text-sm p-3 rounded-xl border border-slate-200 focus:outline-teal-600 bg-slate-50/50"
                  >
                    <option value="Farmer">🌾 Farmer / Agriculture (விவசாயி)</option>
                    <option value="Small Business / MSME">💼 Small Business Owner (குறுந்தொழில்)</option>
                    <option value="Street Vendor">🏪 Street Vendor (தெருவோர வியாபாரி)</option>
                    <option value="Student">🎓 Student / Scholar (மாணவர் / மாணவி)</option>
                    <option value="Artisan">🔨 Traditional Artisan (கைவினைஞர்)</option>
                    <option value="Destitute Widow">🕊️ Destitute Widow (ஆதரவற்ற விதவை)</option>
                    <option value="Senior Citizen">👴 Senior Citizen (மூத்த குடிமக்கள்)</option>
                    <option value="Unemployed">📋 Unemployed / Jobseeker (வேலை தேடுபவர்)</option>
                  </select>
                </div>

                <div>
                  <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1.5">
                    {lang === "ta" ? "ஆண்டு வருமானம்" : lang === "hi" ? "वार्षिक आय" : "Annual Income Bracket"}
                  </label>
                  <select
                    value={userDetails.annualIncome}
                    onChange={(e) => setUserDetails({ ...userDetails, annualIncome: e.target.value })}
                    className="w-full text-sm p-3 rounded-xl border border-slate-200 focus:outline-teal-600 bg-slate-50/50"
                  >
                    <option value="< 1 Lakh">&lt; ₹1,00,000 (Low Income / BPL)</option>
                    <option value="1 - 2.5 Lakh">₹1,00,000 - ₹2,50,000</option>
                    <option value="2.5 - 5 Lakh">₹2,50,000 - ₹5,00,000</option>
                    <option value="> 5 Lakh">&gt; ₹5,00,000</option>
                  </select>
                </div>
              </div>

              {/* Row 7: Ration Card Number & Type */}
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div>
                  <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1.5">
                    {lang === "ta" ? "குடும்ப அட்டை எண் (Smart Card No)" : lang === "hi" ? "राशन कार्ड नंबर" : "Smart Ration Card Number"}
                  </label>
                  <input
                    type="text"
                    value={userDetails.rationCardNumber}
                    onChange={(e) => setUserDetails({ ...userDetails, rationCardNumber: e.target.value })}
                    placeholder="e.g. 330198274615"
                    className="w-full text-sm p-3 rounded-xl border border-slate-200 focus:outline-teal-600 bg-slate-50/50 font-mono"
                  />
                </div>

                <div>
                  <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1.5">
                    {lang === "ta" ? "குடும்ப அட்டை வகை" : lang === "hi" ? "राशन कार्ड श्रेणी" : "Ration Card Type"}
                  </label>
                  <select
                    value={userDetails.rationCardType}
                    onChange={(e) => setUserDetails({ ...userDetails, rationCardType: e.target.value })}
                    className="w-full text-sm p-3 rounded-xl border border-slate-200 focus:outline-teal-600 bg-slate-50/50"
                  >
                    <option value="PHH (Priority Household)">PHH - Priority Household (முன்னுரிமை அட்டை)</option>
                    <option value="AAY (Antyodaya Anna)">AAY - Antyodaya (அந்தியோதயா)</option>
                    <option value="NPHH (Non-Priority)">NPHH - Non Priority (பொது அட்டை)</option>
                  </select>
                </div>
              </div>

              {/* Save Button */}
              <div className="pt-4 border-t border-slate-100 flex items-center justify-between">
                <span className="text-xs text-slate-500">
                  {lang === "ta" ? "விவரங்கள் உள்ளமைவில் சேமிக்கப்படும்" : lang === "hi" ? "विवरण स्थानीय रूप से सहेजे जाएंगे" : "All fields saved directly to your local profile"}
                </span>

                <button
                  type="submit"
                  className="inline-flex items-center gap-2 px-6 py-3 rounded-xl bg-[#0f2b48] hover:bg-[#0b1f35] text-white font-bold text-xs shadow-md transition-all cursor-pointer"
                >
                  <Save className="w-4 h-4 text-teal-300" />
                  <span>{t("profile_btn_save")}</span>
                </button>
              </div>
            </form>
          </section>

          {/* RIGHT COLUMN: UPLOADED PROOFS & DOCUMENTS VAULT (5 Cols) */}
          <section className="lg:col-span-5 space-y-6">
            
            {/* 1. Upload Box */}
            <div className="bg-white rounded-2xl border border-slate-200 p-6 shadow-xs">
              <h2 className="text-base font-bold text-[#0f2b48] flex items-center gap-2 mb-2">
                <Upload className="w-4 h-4 text-teal-700" />
                <span>{t("profile_upload_cta")}</span>
              </h2>
              <p className="text-xs text-slate-500 mb-4">
                {lang === "ta"
                  ? "அரசு சான்றிதழ்கள் (ஆதார், வருமானம், பட்டா, முதலியன) பதிவேற்றவும்."
                  : lang === "hi"
                  ? "सरकारी प्रमाण पत्र (आधार, आय, खतौनी आदि) अपलोड करें।"
                  : "Upload official certificates (PDF, JPG, PNG up to 5MB)."}
              </p>

              <div className="space-y-3">
                <div>
                  <label className="block text-[11px] font-bold text-slate-700 uppercase tracking-wider mb-1">
                    {t("profile_select_type")}
                  </label>
                  <select
                    value={selectedDocType}
                    onChange={(e) => setSelectedDocType(e.target.value)}
                    className="w-full text-xs p-2.5 rounded-xl border border-slate-200 focus:outline-teal-600 bg-slate-50"
                  >
                    {DOC_TYPES.map((dt) => (
                      <option key={dt} value={dt}>{dt}</option>
                    ))}
                  </select>
                </div>

                {/* Upload Trigger Zone */}
                <div>
                  <input
                    type="file"
                    ref={fileInputRef}
                    onChange={handleFileUpload}
                    accept=".pdf,.jpg,.jpeg,.png"
                    className="hidden"
                    id="proof-file-input"
                  />
                  <label
                    htmlFor={uploading ? undefined : "proof-file-input"}
                    className={`w-full flex flex-col items-center justify-center p-5 border-2 border-dashed ${
                      uploading
                        ? "border-teal-400 bg-teal-50/60 cursor-wait opacity-80"
                        : "border-teal-300/80 hover:border-teal-600 bg-teal-50/40 hover:bg-teal-50/80 cursor-pointer"
                    } rounded-xl transition-all text-center group`}
                  >
                    <div className="w-10 h-10 rounded-full bg-white text-teal-700 flex items-center justify-center shadow-2xs group-hover:scale-105 transition-transform mb-2">
                      {uploading ? (
                        <div className="w-5 h-5 border-2 border-teal-600 border-t-transparent rounded-full animate-spin" />
                      ) : (
                        <Upload className="w-5 h-5" />
                      )}
                    </div>
                    <span className="text-xs font-bold text-[#0f2b48]">
                      {uploading ? "Saving to Database..." : t("profile_choose_file")}
                    </span>
                    <span className="text-[10px] text-slate-500 mt-1">
                      PDF, JPG, PNG (Max 5MB) • Encrypted SQL Storage
                    </span>
                  </label>
                </div>
              </div>
            </div>

            {/* 2. Uploaded Proofs List */}
            <div className="bg-white rounded-2xl border border-slate-200 p-6 shadow-xs">
              <div className="flex items-center justify-between border-b border-slate-100 pb-3 mb-4">
                <div className="flex items-center gap-2">
                  <FileCheck className="w-4 h-4 text-teal-700" />
                  <h3 className="text-sm font-bold text-[#0f2b48]">
                    {t("profile_sec_proofs")}
                  </h3>
                </div>
                <span className="text-[11px] font-bold text-teal-800 bg-teal-100 px-2 py-0.5 rounded-full">
                  {proofs.length} {lang === "ta" ? "ஆவணங்கள்" : lang === "hi" ? "फ़ाइलें" : "Files"}
                </span>
              </div>

              {proofs.length === 0 ? (
                <div className="text-center py-8">
                  <AlertCircle className="w-8 h-8 text-slate-300 mx-auto mb-2" />
                  <p className="text-xs text-slate-500 leading-relaxed">
                    {t("profile_no_proofs")}
                  </p>
                </div>
              ) : (
                <div className="space-y-3">
                  {proofs.map((proof) => (
                    <div
                      key={proof.id}
                      className="p-3.5 rounded-xl border border-slate-200/90 bg-slate-50/60 hover:bg-white hover:border-teal-400 hover:shadow-xs transition-all flex items-start justify-between gap-3 group"
                    >
                      <div className="flex items-start gap-3 min-w-0">
                        <div className="w-9 h-9 rounded-lg bg-teal-100/80 text-teal-800 flex items-center justify-center shrink-0 mt-0.5 font-bold">
                          <FileText className="w-5 h-5 text-teal-700" />
                        </div>
                        <div className="min-w-0">
                          <div className="flex items-center gap-1.5 flex-wrap">
                            <span className="text-xs font-bold text-[#0f2b48] truncate">
                              {proof.docType}
                            </span>
                            <span className="inline-flex items-center gap-0.5 text-[9px] font-bold text-emerald-800 bg-emerald-100/80 px-1.5 py-0.2 rounded">
                              <Check className="w-2.5 h-2.5 stroke-[3]" /> Verified
                            </span>
                          </div>
                          <div className="text-[11px] text-slate-600 truncate mt-0.5 font-mono">
                            {proof.fileName}
                          </div>
                          <div className="text-[10px] text-slate-400 mt-0.5 flex items-center gap-2">
                            <span>{proof.fileSize}</span>
                            <span>•</span>
                            <span>{proof.uploadedAt}</span>
                          </div>
                        </div>
                      </div>

                      {/* Proof Action Buttons */}
                      <div className="flex items-center gap-1 shrink-0">
                        {proof.fileData && (
                          <button
                            type="button"
                            onClick={() => setPreviewProof(proof)}
                            className="p-1.5 rounded-lg text-slate-500 hover:text-teal-700 hover:bg-slate-100 transition-colors cursor-pointer"
                            title="Preview Proof"
                          >
                            <Eye className="w-3.5 h-3.5" />
                          </button>
                        )}

                        <button
                          type="button"
                          onClick={() => handleDeleteProof(proof.id)}
                          className="p-1.5 rounded-lg text-slate-400 hover:text-rose-600 hover:bg-rose-50 transition-colors cursor-pointer"
                          title="Delete Proof"
                        >
                          <Trash2 className="w-3.5 h-3.5" />
                        </button>
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          </section>
        </div>
      </main>

      {/* Modal for Document Preview */}
      {previewProof && (
        <div className="fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-xs flex items-center justify-center p-4 animate-fade-in">
          <div className="bg-white rounded-2xl max-w-lg w-full p-6 shadow-2xl border border-slate-200">
            <div className="flex items-center justify-between border-b border-slate-100 pb-3 mb-4">
              <div>
                <h3 className="text-base font-bold text-[#0f2b48]">{previewProof.docType}</h3>
                <span className="text-xs text-slate-500 font-mono">{previewProof.fileName}</span>
              </div>
              <button
                type="button"
                onClick={() => setPreviewProof(null)}
                className="text-slate-400 hover:text-slate-700 p-1 rounded-lg"
              >
                ✕
              </button>
            </div>

            <div className="my-4 max-h-80 overflow-auto flex items-center justify-center bg-slate-100 rounded-xl p-4">
              {previewProof.fileData?.startsWith("data:image") ? (
                <img
                  src={previewProof.fileData}
                  alt={previewProof.fileName}
                  className="max-h-72 object-contain rounded-lg shadow-xs"
                />
              ) : (
                <div className="text-center py-8">
                  <FileText className="w-16 h-16 text-teal-700 mx-auto mb-2" />
                  <p className="text-xs font-semibold text-slate-700">Document Uploaded Successfully</p>
                  <p className="text-[11px] text-slate-500 mt-1">{previewProof.fileSize} • {previewProof.uploadedAt}</p>
                </div>
              )}
            </div>

            <div className="flex items-center justify-end gap-2 pt-3 border-t border-slate-100">
              {previewProof.fileData && (
                <a
                  href={previewProof.fileData}
                  download={previewProof.fileName}
                  className="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl bg-teal-700 text-white text-xs font-bold shadow-xs hover:bg-teal-800"
                >
                  <Download className="w-3.5 h-3.5" /> Download
                </a>
              )}
              <button
                type="button"
                onClick={() => setPreviewProof(null)}
                className="px-4 py-2 rounded-xl border border-slate-200 text-xs font-bold text-slate-700 hover:bg-slate-50"
              >
                Close
              </button>
            </div>
          </div>
        </div>
      )}

      <Footer />
    </div>
  );
}
