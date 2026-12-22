"""The fields of the Markaz catalogue and the field each repository belongs to.

Every original repository under the SiteQ8 account has one field here. Forks and
mirrors are listed on their own, so work by other people is never shown as ours.
"""

DOMAINS = [
    ("kuwait-gcc", "Kuwait and Gulf frameworks", "الأطر الكويتية والخليجية",
     "Laws, frameworks and control sets issued in Kuwait and the Gulf, and tools for working to them.",
     "القوانين والأطر والضوابط الصادرة في الكويت ودول الخليج العربي وأدوات العمل بها."),
    ("compliance", "International standards", "المعايير الدولية",
     "Tools for the control frameworks and benchmarks used worldwide.",
     "أدوات لأطر الضوابط ومعايير الإعدادات المعتمدة في العالم."),
    ("ics-ot", "Industrial and connected systems", "الأنظمة الصناعية وإنترنت الأشياء",
     "Security of industrial control, operational technology and connected devices.",
     "أمن أنظمة التحكم الصناعي والتقنيات التشغيلية والأجهزة المتصلة."),
    ("crypto", "Cryptography", "التشفير",
     "Inventories of cryptography, encrypted connections and readiness for the post-quantum era.",
     "جرد خوارزميات التشفير وأمن الاتصالات المشفرة والاستعداد لما بعد الحوسبة الكمية."),
    ("dfir", "Forensics and threat hunting", "التحقيق الرقمي وصيد التهديدات",
     "Incident response, network forensics and detection.",
     "الاستجابة للحوادث وتحليل الأدلة وكشف الهجمات."),
    ("exposure", "Leaks, phishing and impersonation", "التسرب والتصيد وانتحال العلامات",
     "Leaked secrets, phishing sites, lookalike domains and exposed data.",
     "المفاتيح المسربة ومواقع التصيد والنطاقات الشبيهة والبيانات المكشوفة."),
    ("offensive", "Offensive security", "الأمن الهجومي",
     "Penetration testing and vulnerability management.",
     "اختبار الاختراق وإدارة الثغرات."),
    ("cloud", "Cloud and infrastructure", "السحابة والبنية التحتية",
     "Cloud exposure, infrastructure in files and platform security.",
     "الانكشاف في السحابة وتعريف البنية التحتية في ملفات وأمن المنصات."),
    ("hardening", "System hardening", "تحصين الأنظمة",
     "Hardening operating systems to published benchmarks.",
     "تحصين أنظمة التشغيل وفق معايير منشورة."),
    ("architecture", "Security architecture", "المعمارية الأمنية",
     "Trust zones, threat modelling and reference designs.",
     "مناطق الثقة ونمذجة التهديدات والتصاميم المرجعية."),
    ("governance", "Governance and leadership", "الحوكمة والقيادة",
     "Running a security programme and reporting on it.",
     "إدارة برنامج الأمن وكتابة تقاريره."),
    ("ai-security", "AI security", "أمن الذكاء الاصطناعي",
     "Security of language models and the agents built on them.",
     "أمن نماذج اللغة وما يبنى عليها من وكلاء."),
    ("discovery", "Asset and network discovery", "جرد الأصول واكتشاف الشبكات",
     "Inventories, network scanning and searches in public sources.",
     "الجرد ومسح الشبكات والبحث في المصادر العلنية."),
    ("education", "Education and awareness", "التعليم والتوعية",
     "Books, lessons, labs and study material.",
     "كتب ودروس ومختبرات ومواد دراسة."),
    ("community", "Community", "خدمة المجتمع",
     "Applications and sites for everyone in Kuwait and for Arabic readers.",
     "تطبيقات ومواقع لعامة الناس في الكويت ولقراء العربية."),
]

ASSIGN = {
    # Kuwait and Gulf frameworks
    "Kuwait-NBCC": "kuwait-gcc",
    "Sadu": "kuwait-gcc",
    "CORF": "kuwait-gcc",
    "cbk-corf-toolkit": "kuwait-gcc",
    "corf-compliance-tool": "kuwait-gcc",
    "CBK-Compliance-Toolkit": "kuwait-gcc",
    "kuwait-financial-frameworks": "kuwait-gcc",
    "CyberPolicy-KW": "kuwait-gcc",
    "CIS-Kuwait-Assessment": "kuwait-gcc",
    "NCA-ECC-Crosswalk": "kuwait-gcc",
    "Rawshan": "kuwait-gcc",
    "sama-csf-assessment": "kuwait-gcc",
    "Senyar": "kuwait-gcc",
    "Najjab": "kuwait-gcc",
    "gbaseline": "kuwait-gcc",
    "arabic-infosec-policies": "kuwait-gcc",
    "arabic-cis-controls-repo": "kuwait-gcc",
    "M365-Defender-Kuwait-Hunting": "kuwait-gcc",
    "M365-PCI-Kuwait-Scanner": "kuwait-gcc",
    "KWTCyberWatch": "kuwait-gcc",
    "KWT5h13ld": "kuwait-gcc",
    "KWTWatch": "kuwait-gcc",

    # International standards
    "CIS-Audit-Tool": "compliance",
    "CIS-Benchmark-Compliance-Checker": "compliance",
    "cis-controls-platform": "compliance",
    "cis-controls-tool": "compliance",
    "cis-edu-tool": "compliance",
    "cisdash": "compliance",
    "secureops-compass": "compliance",
    "SecAudit": "compliance",

    # Industrial and connected systems
    "ics-iot-ot-hardening": "ics-ot",
    "ics-iot-ot-framework": "ics-ot",
    "0xPlant": "ics-ot",
    "ConduitShield": "ics-ot",
    "FalconOT": "ics-ot",
    "OpenICS-Atlas": "ics-ot",
    "OTAUD": "ics-ot",
    "Dir": "ics-ot",
    "Mirqab": "ics-ot",

    # Cryptography
    "miftah": "crypto",
    "TLSGuard": "crypto",
    "tls-cert-expiry-radar": "crypto",

    # Forensics and threat hunting
    "Athar": "dfir",
    "NetHawk": "dfir",
    "Qassas": "dfir",
    "LLM-DFIR": "dfir",
    "ShadowPulse": "dfir",
    "M365-Defender-Hunting": "dfir",
    "soc-tools": "dfir",
    "secopsdash": "dfir",
    "field-manual": "dfir",
    "Ghirbal": "dfir",

    # Leaks, phishing and impersonation
    "QACyberWatch": "exposure",
    "Tawash": "exposure",
    "Tayyar": "exposure",
    "Asli": "exposure",
    "LeakHound": "exposure",
    "Kashif": "exposure",
    "PhishBOT": "exposure",
    "PhishHunter": "exposure",
    "PhishWatch": "exposure",
    "phishing": "exposure",
    "domain-squatting": "exposure",
    "m365-pci-pan-hunt": "exposure",

    # Offensive security
    "Marsad": "offensive",
    "Raed": "offensive",
    "vulnscan-framework": "offensive",
    "owasp-top10-scanner": "offensive",
    "APIShield": "offensive",
    "sentinel-studio": "offensive",
    "alenezi-tool": "offensive",
    "pythonpentools": "offensive",
    "ctf-notes": "offensive",
    "cvedb-api-dashboard": "offensive",
    "ThreatMapper": "offensive",
    "SiteQ8-CyberToolkit": "offensive",

    # Cloud and infrastructure
    "Raqib": "cloud",
    "InfraCode": "cloud",
    "S7aba": "cloud",
    "openshift": "cloud",
    "secure-api-service": "cloud",

    # System hardening
    "hardnix": "hardening",
    "HardHat": "hardening",
    "PowerShield": "hardening",

    # Security architecture
    "Bunyan": "architecture",
    "Miyar": "architecture",
    "Mimar": "architecture",
    "Naqsha": "architecture",
    "Hisn": "architecture",
    "SecureArch": "architecture",
    "secure-architecture-blueprints": "architecture",
    "security-architecture-motion-lab": "architecture",

    # Governance and leadership
    "Diwan": "governance",
    "CISO-Dashboard": "governance",
    "ciso-executive-dashboard": "governance",
    "cyberstrategy-workbench": "governance",
    "security-leadership-panel": "governance",

    # AI security
    "KaliMCP": "ai-security",
    "MCP-CTF-Demo": "ai-security",
    "CloudMCP-Arsenal": "ai-security",

    # Asset and network discovery
    "Soor": "discovery",
    "NetMap": "discovery",
    "LANEye": "discovery",
    "nmap": "discovery",
    "python_network": "discovery",
    "osint": "discovery",
    "OSINT-Tools": "discovery",
    "PublicEye": "discovery",

    # Education and awareness
    "Wa3i": "education",
    "Manara": "education",
    "Shabakah": "education",
    "scam-game": "education",
    "SC-100": "education",
    "AZ-900-Azure-Fundamentals": "education",
    "mgh-900-github-foundations": "education",
    "Zad": "education",
    "cybersec-toolkit": "education",
    "CyberArsenal": "education",
    "GulfCyber": "education",
    "Cybersecurity-in-the-Gulf": "education",
    "InfoSecPython": "education",
    "powershell": "education",
    "passwordcracking": "education",

    # Community
    "KW-OS": "community",
    "help-eworldq8": "community",
    "digital-inventory": "community",
    "Nokhatha": "community",
    "Wain": "community",
    "MAI": "community",
    "ArabWatch": "community",
    "Quran_Sunna": "community",
    "daily-ayah": "community",
    "duaarepo": "community",
    "Hawqala": "community",
    "sp": "community",
}

# Left out of the catalogue: the profile, the catalogue itself and guides on
# using office tools, which are not security work.
EXCLUDE = {"SiteQ8", "Markaz"}
EXCLUDE_ENDING = ("-recommendations",)


def left_out(name):
    return name in EXCLUDE or name.endswith(EXCLUDE_ENDING)


def maturity(repo):
    """Classify how far along a repository is, from its own metadata."""
    size = repo["size"]
    has_desc = bool(repo["description"])
    if size >= 400 and has_desc and repo["has_pages"]:
        return "flagship"
    if size >= 40 and has_desc:
        return "active"
    return "seed"
