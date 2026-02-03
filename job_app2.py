import streamlit as st
import pandas as pd
import datetime
import time 
import random 
from urllib.parse import quote, quote_plus

# ---------------------------------------------------------
# 1. CONFIGURATION & STYLING
# ---------------------------------------------------------
st.set_page_config(
    page_title="HaMmE Executive V7.1",
    page_icon="🦅", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .stButton>button {border-radius: 20px; font-weight: bold;}
    .idea-card {background-color: #e3f2fd; padding: 20px; border-radius: 15px; border-left: 6px solid #1976d2; margin-bottom: 10px;}
    .growth-card {background-color: #f1f8e9; padding: 15px; border-radius: 10px; border-left: 5px solid #43a047;}
    /* Make the sidebar tip text easier to read */
    .stAlert {text-align: left; font-size: 0.95em;}
</style>
""", unsafe_allow_html=True)

# --- Localization ---
TRANS = {
    "en": {
        "title": "HaMmE Executive Command Center",
        "sidebar_title": "Executive Deck",
        "loc_select": "Target Locations",
        "tab_search": "🔍 Search Engine",
        "tab_strat": "🧠 Strategic AI",
        "tab_dash": "📊 Tracker & KPIs",
        "tab_growth": "🚀 Growth & Innovation",
        "welcome": "System V7.1: Bilingual Tips & Real-time Clock Active.",
        "analyze_btn": "⚡ Analyze & Calculate Score",
        "market_header": "UAE Healthcare Market Intelligence",
        "action_header": "Executive Action Plan",
        "tracker_header": "Opportunity Tracker",
        "add_job": "Add Job to List",
        "export_excel": "Download Report (Excel)"
    },
    "ar": {
        "title": "HaMmE - مركز القيادة التنفيذي",
        "sidebar_title": "لوحة العمليات",
        "loc_select": "المواقع المستهدفة",
        "tab_search": "🔍 محرك البحث",
        "tab_strat": "🧠 الذكاء الاستراتيجي",
        "tab_dash": "📊 الجدول والمؤشرات",
        "tab_growth": "🚀 النمو والابتكار",
        "welcome": "النظام V7.1: تم تفعيل التوقيت والنصائح المزدوجة.",
        "analyze_btn": "⚡ تحليل الوظيفة وحساب النسبة",
        "market_header": "تقرير ذكاء السوق - الرعاية الصحية",
        "action_header": "خطة العمل والتنفيذ",
        "tracker_header": "جدول تتبع الفرص",
        "add_job": "إضافة وظيفة للقائمة",
        "export_excel": "تحميل التقرير (Excel)"
    }
}

# --- Candidate Data ---
CANDIDATE_PROFILE = {
    "Years": 14,
    "Keywords_Master_List": ["Operations", "Strategy", "Revenue", "Compliance", "DOH", "DHA", "Audit", "KPI", "P&L", "Quality", "Clinic", "Management", "Budget", "JCI"]
}

# --- DATA: BILINGUAL TIPS (NEW) ---
BILINGUAL_TIPS = [
    "💡 **Mindset:** Executives hire problem solvers, not just managers.\n\n🧠 **العقلية:** المدراء التنفيذيون يوظفون حلالي المشاكل، وليس مجرد مديرين.",
    "💡 **Focus:** Revenue per Square Meter is a key metric for clinics.\n\n📊 **التركيز:** العائد لكل متر مربع هو مقياس رئيسي لكفاءة العيادة.",
    "💡 **Interview:** Ask: 'What is the biggest operational bottleneck you face?'\n\n🎤 **المقابلة:** اسألهم: 'ما هي أكبر عقبة تشغيلية تواجهونها حالياً؟'",
    "💡 **Data:** Always back your claims with %, $, or Time Saved.\n\n📈 **البيانات:** ادعم كلامك دائماً بالنسب المئوية، الأرقام المالية، أو الوقت الذي وفرته.",
    "💡 **Team:** Praise in public, correct in private.\n\n🤝 **القيادة:** امدح فريقك في الععلن، وصحح أخطاءهم في السر.",
    "💡 **Strategy:** Compliance (DOH/DHA) is a competitive advantage, not a burden.\n\n🛡️ **الاستراتيجية:** الامتثال لـ DOH/DHA هو ميزة تنافسية، وليس عبئاً.",
    "💡 **Growth:** Your network is your net worth. Message 1 Medical Director today.\n\n🌐 **النمو:** شبكة علاقاتك هي ثروتك. راسل مديراً طبياً واحداً اليوم.",
    "💡 **Patient:** A complaint is a gift. It tells you exactly what to fix.\n\nheart **المريض:** شكوى المريض هي هدية؛ لأنها تخبرك بالضبط ماذا يجب أن تصلح."
]

# --- Ideas Data ---
REVENUE_IDEAS = [
    "💰 **Dynamic Pricing Model:** Implement 'Happy Hour' pricing for Laser/Facials on slow days (e.g., Tuesday 10 AM - 2 PM) to maximize utilization.",
    "💰 **Corporate Wellness Packages:** Don't wait for patients. Partner with local companies in Al Ain/Abu Dhabi to offer 'Executive Checkups' for their staff.",
    "💰 **The 'Membership' Model:** Shift from 'Pay-per-visit' to 'Annual Beauty Membership' (Subscription model) to guarantee cash flow.",
    "💰 **Post-Op Home Care:** Launch a premium 'Nurse Home Visit' service for post-surgery aesthetics (high margin, high patient satisfaction).",
    "💰 **Pharmacy Cross-Sell:** Train receptionists to check if patients need refills on chronic meds 2 days before appointment."
]

MARKETING_IDEAS = [
    "📣 **'The Journey' Campaign:** Instead of posting Before/After photos only, post a video of the patient's entire journey (Consultation -> Fear -> Treatment -> Happiness).",
    "📣 **Google Maps SEO:** Asking patients to review immediately while paying at the counter boosts SEO by 40%. Incentivize staff for mentions.",
    "📣 **Micro-Influencers:** Stop paying celebrities. Find local 'Moms' in Al Ain with 5k followers. They have higher trust and conversion rates.",
    "📣 **'Ask the Doctor' Live:** Weekly 15-min Instagram Live Q&A. Builds massive trust and authority for the clinic.",
    "📣 **Referral Gamification:** Give patients a 'Golden Ticket' (Physical card) to give to a friend for a free consultation. Physical cards feel valuable."
]

LEADERSHIP_IDEAS = [
    "🚀 **The 15-Min Standup:** Start every day with a 15-min huddle. Review yesterday's numbers and today's VIP patients. No sitting down.",
    "🚀 **'Gemba' Walks:** Don't manage from the office. Spend 1 hour/day sitting in the waiting area to see what patients see.",
    "🚀 **The 'No-Blame' Autopsy:** When a mistake happens, focus on 'Process Failure' not 'Person Failure'. Staff will hide mistakes if they fear punishment.",
    "🚀 **Cross-Training:** Train nurses on reception tasks. If a receptionist is sick, operations don't stop.",
    "🚀 **Shadowing:** Make the Marketing team shadow the Doctors for 1 day. They will write better ads."
]

GROWTH_RESOURCES = [
    "🎓 **CPHQ (Certified Professional in Healthcare Quality):** Gold standard for Quality Managers.",
    "🎓 **PMP (Project Management Professional):** Makes you eligible for 'Director of Projects' roles.",
    "📚 **Book: 'If Disney Ran Your Hospital':** Best book on Patient Experience (9/10 recommended).",
    "📚 **Book: 'Lean Hospitals':** Bible for operational efficiency.",
    "🌐 **Trend:** Learn 'Telehealth Operations'. It's the future of UAE healthcare."
]

# --- Search Data ---
LOCATIONS_LIST = ["United Arab Emirates", "Abu Dhabi", "Dubai", "Al Ain", "Sharjah"]
JOB_TITLES_FULL = ["General Manager Healthcare", "Managing Director Healthcare", "Operations Director Clinic", "Clinic Manager", "Senior Clinic Manager", "Medical Center Manager", "Aesthetic Clinic Manager", "Business Development Manager Healthcare", "Patient Experience Manager"]
CLUSTERS = {"⚡ All Titles (Smart Search)": ["Healthcare Operations Manager", "Clinic Manager", "Medical Director"], "⚡ Leadership": ["General Manager Healthcare", "Managing Director"], "⚡ Operations": ["Clinic Manager", "Center Manager"], "📝 Individual": JOB_TITLES_FULL}

JOB_BOARDS = {
    "LinkedIn Jobs": "https://www.linkedin.com/jobs/search/?keywords={}&location={}{}",
    "Indeed UAE": "https://ae.indeed.com/jobs?q={}&l={}{}",
    "Google Jobs": "https://www.google.com/search?ibp=htl;jobs&q={}{}", 
    "Bayt": "https://www.bayt.com/en/uae/jobs/q/{}/l/{}/{}",
    "Naukri Gulf": "https://www.naukrigulf.com/search-jobs?keywords={}&location={}", 
    "Gulf Talent": "https://www.gulftalent.com/uae/jobs?q={}&pos_loc={}",
    "Glassdoor UAE": "https://www.glassdoor.com/Job/united-arab-emirates-jobs-SRCH_IL.0,20_IN211.htm?sc.keyword={}"
}
DIRECT_PATTERNS = {"🏥 Hospitals (Direct)": 'site:ae "Hospital" career "{}"', "💉 Aesthetic (Direct)": 'site:ae "Clinic" jobs "{}"', "🏢 Private Groups": 'site:ae "Medical Group" vacancies "{}"'}

# ---------------------------------------------------------
# 2. HELPER FUNCTIONS
# ---------------------------------------------------------
def clean_query(platform_name, title):
    if platform_name in ["Indeed UAE", "Google Jobs", "Glassdoor UAE", "Bayt", "Naukri Gulf", "Gulf Talent"]:
        return title.replace("(", "").replace(")", "").replace(" OR ", " ").replace(" AND ", " ")
    return title

def build_search_url(platform_name, platform_url_or_pattern, title, locations, freshness_days):
    if len(locations) > 1:
        final_loc = "United Arab Emirates" if platform_name in ["Indeed UAE", "Bayt", "Gulf Talent", "Glassdoor UAE", "Naukri Gulf"] else " OR ".join(locations)
    elif len(locations) == 1: final_loc = locations[0]
    else: final_loc = "United Arab Emirates"
    
    clean_title = clean_query(platform_name, title)
    loc_enc, query_enc = quote(final_loc), quote(clean_title)
    loc_plus, query_plus = quote_plus(final_loc), quote_plus(clean_title)

    url = ""
    if platform_name == "Naukri Gulf": url = f"https://www.naukrigulf.com/search-jobs?keywords={query_plus}&location={loc_plus}"
    elif platform_name == "Gulf Talent": url = f"https://www.gulftalent.com/uae/jobs?q={quote_plus(f'{clean_title} {final_loc}')}"
    elif platform_name == "Glassdoor UAE": url = f"https://www.glassdoor.com/Job/united-arab-emirates-jobs-SRCH_IL.0,20_IN211.htm?sc.keyword={query_plus}"
    elif platform_name in DIRECT_PATTERNS:
        raw_query = DIRECT_PATTERNS[platform_name].format(title.replace('"', '').replace('(', '').replace(')', ''))
        url = f"https://www.google.com/search?q={quote(raw_query)}&tbs=qdr:{'d' if freshness_days==1 else 'w' if freshness_days==7 else 'm'}"
    elif platform_name == "Google Jobs": url = f"https://www.google.com/search?ibp=htl;jobs&q={quote(f'{title} {final_loc}')}&tbs=qdr:{'d' if freshness_days==1 else 'w' if freshness_days==7 else 'm'}"
    elif platform_name == "LinkedIn Jobs": url = platform_url_or_pattern.format(query_enc, loc_enc, "&f_TPR=r86400" if freshness_days==1 else "&f_TPR=r604800" if freshness_days==7 else "")
    elif platform_name == "Indeed UAE": url = platform_url_or_pattern.format(query_enc, loc_enc, f"&fromage={freshness_days}" if freshness_days in [1, 7] else "&fromage=30")
    elif platform_name == "Bayt": url = f"https://www.bayt.com/en/uae/jobs/q/{query_enc}/l/{loc_enc}/"
    else: url = platform_url_or_pattern.format(query_enc, loc_enc)
    return url

# ---------------------------------------------------------
# 3. UI LAYOUT
# ---------------------------------------------------------
col_head1, col_head2 = st.columns([3, 1])
with col_head2:
    lang = st.radio("🌐 Language", ["English", "العربية"], horizontal=True)
txt = TRANS["en"] if lang == "English" else TRANS["ar"]

# --- SIDEBAR: DAILY BRIEFING (UPDATED WITH TIME & BILINGUAL) ---
st.sidebar.title(txt["sidebar_title"])

# Greeting
greeting = "Good Morning" if datetime.datetime.now().hour < 12 else "Good Afternoon"
if datetime.datetime.now().hour >= 18: greeting = "Good Evening"

st.sidebar.markdown(f"### 👋 {greeting}, Haitham")

# Date & Time Display (UAE Time Zone Fix: UTC + 4)
now = datetime.datetime.utcnow() + datetime.timedelta(hours=4)
date_str = now.strftime('%A, %d %B %Y')
time_str = now.strftime('%I:%M %p') # e.g., 05:30 PM

st.sidebar.markdown(f"🗓️ **{date_str}**")
st.sidebar.markdown(f"⏱️ **{time_str}**")

st.sidebar.markdown("---")
# Bilingual Tip
st.sidebar.info(random.choice(BILINGUAL_TIPS))
st.sidebar.markdown("---")

# Filters
selected_locations = st.sidebar.multiselect(txt["loc_select"], LOCATIONS_LIST, default=["Abu Dhabi", "Al Ain", "Dubai"])
all_sources = st.sidebar.checkbox("✅ Select ALL Channels")
if all_sources:
    selected_boards = list(JOB_BOARDS.keys())
    selected_direct = list(DIRECT_PATTERNS.keys())
else:
    selected_boards = st.sidebar.multiselect("Job Boards", list(JOB_BOARDS.keys()), default=["LinkedIn Jobs", "Google Jobs"])
    selected_direct = st.sidebar.multiselect("Direct Sources (X-Ray)", list(DIRECT_PATTERNS.keys()), default=[])
job_role_strategy = st.sidebar.selectbox("Role Strategy", list(CLUSTERS.keys()))
selected_titles = CLUSTERS[job_role_strategy] if job_role_strategy != "📝 Individual Selection" else st.sidebar.multiselect("Select Titles", JOB_TITLES_FULL, default=[JOB_TITLES_FULL[0]])
time_filter = st.sidebar.radio("Time", ["24 Hours", "7 Days", "30 Days"])
freshness_days = 1 if "24" in time_filter else 7 if "7" in time_filter else 30

# --- MAIN PAGE ---
with col_head1:
    st.title(txt["title"])
    st.caption(txt["welcome"])

# --- TABS ---
tab1, tab2, tab4, tab3 = st.tabs([txt["tab_search"], txt["tab_strat"], txt["tab_growth"], txt["tab_dash"]])

# === TAB 1: SEARCH ===
with tab1:
    if st.button("🚀 Launch Search Engine", type="primary"):
        if selected_boards:
            st.markdown("### 🟦 Job Boards")
            for platform in selected_boards:
                st.markdown(f"#### 🔗 {platform}")
                cols = st.columns(3)
                for idx, title in enumerate(selected_titles):
                    url = build_search_url(platform, JOB_BOARDS[platform], title, selected_locations, freshness_days)
                    card_html = f'<a href="{url}" target="_blank" style="text-decoration: none;"><div style="border: 1px solid #ddd; border-radius: 8px; padding: 10px; background: #fff; text-align: center; margin-bottom: 8px; box-shadow: 2px 2px 5px rgba(0,0,0,0.1);"><div style="color: #0066cc; font-weight:bold;">{title[:30]}..</div></div></a>'
                    with cols[idx % 3]: st.markdown(card_html, unsafe_allow_html=True)
        if selected_direct:
            st.markdown("---")
            st.markdown("### 🧬 Direct Sources (X-Ray)")
            for platform in selected_direct:
                url = build_search_url(platform, DIRECT_PATTERNS[platform], title, selected_locations, freshness_days)
                card_html = f'<a href="{url}" target="_blank" style="text-decoration: none;"><div style="border: 1px solid #b3e5fc; border-radius: 8px; padding: 10px; background: #e1f5fe; text-align: center; margin-bottom: 8px;"><div style="color: #0277bd; font-weight:bold;">{title[:30]}..</div><div style="font-size:0.8em">Google X-Ray</div></div></a>'
                with cols[idx % 3]: st.markdown(card_html, unsafe_allow_html=True)

# === TAB 2: STRATEGY ===
with tab2: 
    strat_mode = st.radio("Module", ["A) Analyzer & Scorer", "B) Market Report", "C) Action Plan"], horizontal=True)
    st.markdown("---")
    if "Analyzer" in strat_mode:
        c1, c2 = st.columns([1, 1])
        with c1:
            target_company = st.text_input("Company Name")
            jd_text = st.text_area("Paste Job Description", height=200)
        with c2:
            if st.button(txt["analyze_btn"]):
                if jd_text:
                    matched = [k for k in CANDIDATE_PROFILE['Keywords_Master_List'] if k.lower() in jd_text.lower()]
                    score = min(len(matched) * 10, 95) + random.randint(1, 4)
                    my_bar = st.progress(0)
                    for p in range(score): time.sleep(0.01); my_bar.progress(p+1)
                    if score > 75: st.balloons(); st.success(f"🚀 Score: {score}%")
                    else: st.warning(f"⚠️ Score: {score}%")
                    st.write(f"**Keywords:** {', '.join(matched)}")
                    st.code(f"Leveraging 14 years in UAE healthcare (One Touch Medical), I offer {target_company} expertise in DOH compliance & revenue growth.", language="text")
                else: st.error("Paste JD first.")
    elif "Market" in strat_mode:
        st.header(txt["market_header"])
        st.table(pd.DataFrame({"Role": ["Clinic Manager", "Ops Director"], "Salary (AED)": ["25k-35k", "45k-60k"]}))
    elif "Action" in strat_mode:
        st.header(txt["action_header"])
        st.markdown("1. **Day 1:** Apply (Competitors).\n2. **Day 3:** LinkedIn Networking.")

# === TAB 4: GROWTH & INNOVATION ===
with tab4:
    st.header(txt["tab_growth"])
    st.markdown("💡 *Use these ideas in interviews to prove you are a Visionary Leader.*")
    col_idea1, col_idea2, col_idea3 = st.columns(3)
    with col_idea1:
        if st.button("💰 Generate Revenue Idea"):
            idea = random.choice(REVENUE_IDEAS)
            st.snow()
            st.markdown(f"<div class='idea-card'>{idea}</div>", unsafe_allow_html=True)
    with col_idea2:
        if st.button("📣 Generate Marketing Campaign"):
            idea = random.choice(MARKETING_IDEAS)
            st.markdown(f"<div class='idea-card'>{idea}</div>", unsafe_allow_html=True)
    with col_idea3:
        if st.button("🚀 Generate Leadership Hack"):
            idea = random.choice(LEADERSHIP_IDEAS)
            st.markdown(f"<div class='idea-card'>{idea}</div>", unsafe_allow_html=True)

    st.markdown("---")
    st.subheader("📚 Executive Learning Path (UAE Context)")
    for item in GROWTH_RESOURCES:
        st.markdown(f"<div class='growth-card'>{item}</div>", unsafe_allow_html=True)

# === TAB 3: TRACKER ===
with tab3: 
    st.subheader(txt["tracker_header"])
    if 'jobs_db' not in st.session_state: st.session_state.jobs_db = pd.DataFrame(columns=["Title", "Company", "Link"])
    with st.expander(txt["add_job"], expanded=True):
        c1, c2 = st.columns([1, 1])
        t_in = c1.text_input("Title"); l_in = c2.text_input("Link")
        if st.button("Save Job"):
            st.balloons()
            st.session_state.jobs_db = pd.concat([st.session_state.jobs_db, pd.DataFrame([{"Title": t_in, "Company": "N/A", "Link": l_in}])], ignore_index=True)
            st.success("Saved!")
            time.sleep(1); st.rerun()
    st.dataframe(st.session_state.jobs_db, use_container_width=True)
    if not st.session_state.jobs_db.empty:
        from io import BytesIO
        output = BytesIO()
        with pd.ExcelWriter(output, engine='openpyxl') as writer: st.session_state.jobs_db.to_excel(writer, index=False)
        st.download_button(label=txt["export_excel"], data=output.getvalue(), file_name="HaMmE_Jobs.xlsx", mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
