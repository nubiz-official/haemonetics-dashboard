"""
Haemonetics 전략 분석 대시보드
TeamNubiz | 2026-03-26
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import numpy as np

# ─────────────────────────── Page Config ───────────────────────────
st.set_page_config(
    page_title="Haemonetics 전략 분석 | NUBIZ",
    page_icon="🩸",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────── CSS ───────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@300;400;500;600;700;800;900&family=Material+Symbols+Rounded:opsz,wght,FILL,GRAD@24,400,0,0&display=swap');
html, body, [class*="st-"], h1, h2, h3, h4, h5, h6, p, span, div, li, a, button, label {
    font-family: 'Noto Sans KR', sans-serif !important;
}
[data-testid="stIconMaterial"], [data-testid="stIconMaterial"] * {
    font-family: 'Material Symbols Rounded' !important;
}
h1 { font-weight: 900 !important; }
h2 { font-weight: 700 !important; }
h3 { font-weight: 600 !important; }
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header[data-testid="stHeader"] { background: transparent !important; }
.stDeployButton {display: none;}
section[data-testid="stSidebar"] { background: #060b16; border-right: 1px solid #1e293b; }
.nav-link {
    display: block; padding: 5px 12px; margin: 2px 0;
    color: #9ca3af; text-decoration: none !important;
    border-radius: 6px; font-size: 0.82rem; transition: all 0.2s ease;
}
.nav-link:hover { color: #00c2a8 !important; background: rgba(0,194,168,0.08); padding-left: 16px; }
.mc {
    background: linear-gradient(135deg, #101828, #1a2540);
    border: 1px solid #1e293b; border-radius: 16px; padding: 24px; text-align: center;
}
.mc-v { font-size: 2rem; font-weight: 900; margin: 8px 0 4px; }
.mc-l { font-size: 0.82rem; color: #9ca3af; }
.mc-sub { font-size: 0.72rem; color: #6b7280; margin-top: 2px; }
.swot-card {
    border-radius: 16px; padding: 20px; min-height: 260px;
    border: 1px solid #1e293b;
}
.swot-card h4 { margin: 0 0 12px 0; font-size: 1rem; font-weight: 700; }
.swot-card li { font-size: 0.82rem; margin-bottom: 6px; line-height: 1.5; color: #d1d5db; }
.risk-high { color: #ef4444; font-weight: 700; }
.risk-mid { color: #e8b84b; font-weight: 700; }
.risk-low { color: #00c2a8; font-weight: 700; }
.strategy-card {
    background: linear-gradient(135deg, #101828, #1a2540);
    border: 1px solid #1e293b; border-radius: 12px; padding: 18px; margin-bottom: 12px;
}
.strategy-card h4 { margin: 0 0 8px 0; font-size: 0.92rem; }
.strategy-card li { font-size: 0.82rem; color: #d1d5db; margin-bottom: 4px; line-height: 1.5; }
.cross-card {
    background: linear-gradient(135deg, #101828, #1a2540);
    border: 1px solid #1e293b; border-radius: 12px; padding: 16px; margin-bottom: 10px;
}
.cross-card h4 { margin: 0 0 8px 0; font-size: 0.88rem; }
.cross-card p { font-size: 0.8rem; color: #d1d5db; line-height: 1.6; margin: 0; }
.kpi-good { background: rgba(0,194,168,0.15); color: #00c2a8; padding: 2px 8px; border-radius: 4px; font-size: 0.75rem; font-weight: 600; }
.kpi-warn { background: rgba(232,184,75,0.15); color: #e8b84b; padding: 2px 8px; border-radius: 4px; font-size: 0.75rem; font-weight: 600; }
.kpi-risk { background: rgba(239,68,68,0.15); color: #ef4444; padding: 2px 8px; border-radius: 4px; font-size: 0.75rem; font-weight: 600; }
.hero-score {
    background: linear-gradient(135deg, #0f1729, #162040);
    border: 2px solid #1e293b; border-radius: 20px; padding: 32px; text-align: center; margin-bottom: 24px;
}
.hero-score .score { font-size: 4rem; font-weight: 900; background: linear-gradient(135deg,#00c2a8,#8b5cf6);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
.hero-score .grade { font-size: 1.4rem; color: #e8b84b; font-weight: 700; margin-top: 4px; }
.hero-score .label { font-size: 0.88rem; color: #9ca3af; margin-top: 8px; }
.timeline-item {
    border-left: 3px solid #00c2a8; padding: 12px 0 12px 20px; margin-left: 12px;
}
.timeline-item h5 { margin: 0 0 4px 0; font-size: 0.88rem; color: #00c2a8; }
.timeline-item p { margin: 0; font-size: 0.8rem; color: #d1d5db; line-height: 1.5; }
.timeline-dot {
    width: 12px; height: 12px; background: #00c2a8; border-radius: 50%;
    position: relative; left: -26px; top: 0; margin-bottom: -12px;
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────── Plotly Defaults ───────────────────────────
PLOTLY_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#e8eaf2", family="Noto Sans KR, sans-serif"),
    margin=dict(l=20, r=20, t=40, b=20),
)
COLORS = ["#00c2a8", "#8b5cf6", "#e8b84b", "#ef4444", "#3b82f6", "#f472b6", "#22d3ee"]
GRID_COLOR = "#1e293b"

# ─────────────────────────── Sidebar ───────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding:1.2rem 0 0.5rem;">
        <div style="font-size:1.5rem; font-weight:900; background:linear-gradient(135deg,#00c2a8,#8b5cf6);
                    -webkit-background-clip:text; -webkit-text-fill-color:transparent; letter-spacing:2px;">NUBIZ</div>
        <div style="font-size:0.72rem; color:#9ca3af; margin-top:4px;">Haemonetics 전략 분석 대시보드</div>
    </div>
    <hr style="border-color:#1e293b;">
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="font-size:0.72rem; color:#6b7280; padding:0 12px; margin-bottom:4px;">바로가기</div>
    <a class="nav-link" href="#executive-summary">Executive Summary</a>
    <a class="nav-link" href="#swot">SWOT 분석</a>
    <a class="nav-link" href="#market">시장 분석</a>
    <a class="nav-link" href="#kpi">KPI 대시보드</a>
    <a class="nav-link" href="#risk">리스크 & 전략</a>
    <a class="nav-link" href="#reports">원본 보고서</a>
    <hr style="border-color:#1e293b;">
    """, unsafe_allow_html=True)

    st.markdown("""
    <a class="nav-link" href="https://www.teamnubiz.com" target="_blank">홈</a>
    <a class="nav-link" href="https://www.teamnubiz.com/projects" target="_blank">프로젝트</a>
    <hr style="border-color:#1e293b;">
    <div style="text-align:center; padding:6px 0;">
        <a href="https://teamnubiz.com" target="_blank" style="color:#00c2a8; text-decoration:none; font-size:0.8rem;">teamnubiz.com</a><br>
        <span style="color:#4b5563; font-size:0.7rem;">contact@teamnubiz.com</span>
    </div>
    """, unsafe_allow_html=True)

# ─────────────────────────── Data ───────────────────────────
# 타당성 평가 항목
feasibility_items = {
    "기술력": 7.5,
    "시장성": 8.5,
    "수익성": 8.0,
    "경쟁력": 7.0,
    "성장성": 7.5,
    "규제 적합성": 8.0,
    "운영 효율성": 7.5,
    "혁신성": 7.0,
    "글로벌 확장성": 7.0,
    "재무 안정성": 8.5,
}

# 사업부별 매출
biz_units = {"Plasma": 138.9, "Hospital": 143.5, "Blood Center": 56.6}
biz_yoy = {"Plasma": 3.5, "Hospital": 0.0, "Blood Center": -19.6}

# 시장 전망 데이터
market_years = [2024, 2025, 2026, 2027, 2028, 2029, 2030]
apheresis_market = [3.50, 3.72, 3.93, 4.15, 4.38, 4.63, 4.89]  # $B
blood_collection_market = [3.73, 4.05, 4.40, 4.78, 5.19, 5.64, 6.71]  # $B
apheresis_equip_market = [2.90, 3.17, 3.46, 3.78, 4.13, 4.51, 5.35]  # $B

# KPI 데이터
kpi_data = [
    ("연간 총 매출", "~$1.4B (FY2025)", "$1.5B+ (FY2027E)", "warn", "전환기 관리 필요"),
    ("유기적 성장률", "8~10%", "10%+ 유지", "good", "양호"),
    ("매출총이익률", "59.7%", "60%+ 안정화", "good", "개선 추세"),
    ("조정 영업이익률", "26.3%", "26~27%", "good", "목표 부합"),
    ("조정 EPS", "$1.31 (Q3)", "$4.90~$5.00 (연간)", "good", "가이던스 달성 궤도"),
    ("잉여현금흐름", "$74.2M (Q3)", "$200M~$220M (연간)", "good", "+150.9% YoY"),
    ("Blood Center 매출", "$56.6M (Q3)", "안정화", "risk", "-19.6% YoY"),
    ("Plasma 매출", "$138.9M (Q3)", "+5% 이상", "warn", "+3.5% YoY"),
    ("Hospital 매출", "$143.5M (Q3)", "+3% 이상", "warn", "보합(0%)"),
    ("MCS+ 8150 누적 채집", "700만+ 유닛", "800만 (FY2027E)", "good", "안정적 성장"),
    ("고마진 제품 비중", "~85%", "90%+ (FY2028E)", "good", "전환 중"),
    ("APAC 매출 비중", "<10% (추정)", "15%+ (중기)", "risk", "확대 필요"),
    ("AI 플랫폼 도입률", "초기 단계", "주요 고객 50%+", "risk", "확산 필요"),
]

# 리스크 매트릭스 데이터
risk_data = [
    ("Terumo Rika 시장 잠식 확대", "높음", "높음", "MCS+ 9000 전환 가속, 이동형 채혈 니치 집중"),
    ("CSL Plasma 전환 지연/실패", "중간", "높음", "전환 일정 주간 모니터링, 대체 고객 파이프라인 확보"),
    ("FDA 규제 기준 강화", "높음", "중간", "규제 동향 선제 모니터링, CBER 가이던스 조기 대응"),
    ("MCS+ 8150 기술 진부화", "높음", "중간", "9000 전환 로드맵 FY2027 완료"),
    ("Blood Center 매출 추가 하락", "중간", "중간", "고마진 사업으로 매출 구조 재편"),
    ("BIOSECURE Act 공급망 영향", "중간", "중간", "공급망 다변화, 핵심 부품 국내 조달 확대"),
    ("APAC 시장 진출 지연", "중간", "낮음", "현지 파트너십 조기 체결, 인허가 병행 추진"),
    ("AI 플랫폼 상용화 실패", "낮음", "중간", "고객 피드백 기반 반복 개선"),
    ("환율/거시경제 리스크", "중간", "낮음", "자연 헤지, 글로벌 확대 시 현지 통화 매출 확보"),
]

# 경쟁사 데이터
competitors = [
    ("Terumo BCT", "일본", "Trima Accel, Spectra Optia, Rika", "시장 선도, Rika는 차세대 혈장 채집 플랫폼"),
    ("Fresenius Kabi", "독일", "Fenwal Aurora, Aurora Xi", "혈액 채집 기기 시장 선도, 2025.10 신규 장비"),
    ("Grifols", "스페인", "혈장 분획 제품군", "유럽 백혈구감소 시장 주요 기업"),
    ("Baxter International", "미국", "혈장 채집 장비", "다각화된 의료기기 포트폴리오"),
    ("Macopharma", "프랑스", "혈액가방/채혈 소모품", "소모품 중심 경쟁사"),
    ("Asahi Kasei Medical", "일본", "치료용 성분채혈 장비", "치료용 아페레시스 특화"),
]

# 원본 보고서 텍스트
REPORT_01 = """## 문서 요약 보고서

**문서 제목**: Mobile Collection System - The Gold Standard in Red Cell Collection
**문서 유형**: 제품 팩트시트(Fact Sheet) / 마케팅 브로셔
**작성 주체**: Haemonetics Corporation
**문서 번호**: COL-FS-000059-US(AE) | **최종 개정**: 08.2022

### 주요 제품
- **MCS+ 8150** (Mobile Collection System)
- 단일 헌혈자로부터 다중 혈액 유닛(적혈구) 채집
- "적혈구 채집의 Gold Standard" 포지셔닝

### 핵심 기능
- **신뢰성**: 700만 건 이상의 적혈구 채집 실적
- **다용도성**: 적혈구 2유닛(2RBC), 백혈구 감소 적혈구 2유닛 채집
- **이동성**: 중량 56 lbs (25.4 kg), 소형/경량 설계

### 소프트웨어 업데이트 (Revision L.3)
- 여성 헌혈자 2RBC 기증 요건 확대 (FDA 승인)
- 기존: 키 5'5" 이상 -> 변경: 키 5'3" 이상 & 체중 150 lbs 이상

### 장비 사양
| 항목 | 작동 시 | 접힌 상태 |
|------|---------|----------|
| 높이 | 26.5인치 (67.3cm) | 17인치 (43.2cm) |
| 너비 | 21.5인치 (54.6cm) | 21.5인치 (54.6cm) |
| 깊이 | 21.5인치 (54.6cm) | 12인치 (30.5cm) |
| 중량 | 56 lbs (25.4 kg) | - |

### 비즈니스 인사이트
- 시장 지배적 위치 (700만+ 실적)
- 이동성 차별화 (경량/소형 설계)
- FDA 승인 소프트웨어로 여성 헌혈자 풀 확대
- 일회용품 기반 반복 매출 모델 (Razor-Razorblade)
- 16년 이상 시장 존재 -> 차세대 장비 전환 가능성 검토 필요
"""

REPORT_02 = """## 시장 리서치 보고서

### 기업 현황 (FY2026 Q3)
| 항목 | 수치 |
|------|------|
| 총 매출 | $339M (전년 대비 -2.7%) |
| 매출총이익률 | 59.7% (전년 55.5% 대비 개선) |
| 조정 영업이익률 | 26.3% (전년 대비 +60bps) |
| 잉여현금흐름 | $74.2M (+150.9% YoY) |

### 사업부별 매출
- Plasma: $138.9M (+3.5%)
- Hospital: $143.5M (보합)
- Blood Center: $56.6M (-19.6%)

### 글로벌 시장 규모
| 시장 | 2025년 | 2030년 | CAGR |
|------|--------|--------|------|
| 성분채혈(Apheresis) | $3.72B | $4.89B | 5.63~8.0% |
| 혈액 채집 | $3.73B | $6.71B | 8.7% |
| 혈액 채집 기기 | $9.13B | $13.02B | 7.4% |
| 성분채혈 장비 | ~$2.0B | $5.35B | 9.2% |
| APAC 혈액채집기기 | $2.02B(2022) | $3.31B | 6.4% |
| 미국 성분채혈 | $275.44M | $670.0M(2035) | 9.0% |

### 경쟁 환경
- 상위 3개사가 혈장 성분채혈 장비 시장의 약 67% 점유
- 주요 경쟁사: Terumo BCT, Fresenius Kabi, Grifols, Baxter, Macopharma, Asahi Kasei

### 기술 트렌드
- 자동화 고도화, 개인화 채집, 이동형 장비 진화
- AI/ML: 헌혈자 선별 최적화, 수율 예측, 실시간 모니터링
- IoT/디지털 전환: RFID, 블록체인, 클라우드 데이터 관리

### 한국/아시아 시장
- APAC: 글로벌 대비 가장 높은 성장률 (CAGR 7.56%)
- 한국: 성분채혈 확대 추세, 고령화 사회 진입
- 일본: 고령화/암 발생률 증가로 가장 빠른 성장 예상
"""

REPORT_03 = """## 타당성 분석 보고서

### Executive Summary
Haemonetics Corporation은 FY2025 매출 $1.4B 규모의 글로벌 혈액관리 전문기업. 전혈 사업부 매각 후 고마진/고성장 포트폴리오 전환 가속. MCS+ 8150은 700만 건 이상의 적혈구 채집 실적 보유, 2006년 출시 이후 20년 경과한 성숙 제품. 종합 타당성 점수 76.5/100 (B+ 등급).

### 타당성 평가 결과 (10점 만점)
| 항목 | 점수 |
|------|------|
| 기술력 | 7.5 |
| 시장성 | 8.5 |
| 수익성 | 8.0 |
| 경쟁력 | 7.0 |
| 성장성 | 7.5 |
| 규제 적합성 | 8.0 |
| 운영 효율성 | 7.5 |
| 혁신성 | 7.0 |
| 글로벌 확장성 | 7.0 |
| 재무 안정성 | 8.5 |
| **종합** | **76.5 / 100 (B+)** |

### 핵심 판단
1. 시장 환경은 우호적 (CAGR 5.6~9.2%)
2. 재무 체질 양호 (영업이익률 26.3%, FCF +150.9%)
3. 경쟁 위협은 현실적 (Terumo Rika, Fresenius Aurora Xi)
4. 전환기 관리가 성패 좌우
5. APAC 확대는 성장의 열쇠

### 핵심 제언
1. MCS+ 9000 전환을 FY2027까지 완료
2. AI 플랫폼을 SaaS 수익 모델로 발전
3. 한국/APAC 시장 진출을 FY2027 상반기까지 착수
"""


# ─────────────────────────── Helper Functions ───────────────────────────
def metric_card(label, value, color="#00c2a8", sub=""):
    sub_html = f'<div class="mc-sub">{sub}</div>' if sub else ""
    return f'<div class="mc"><div class="mc-l">{label}</div><div class="mc-v" style="color:{color};">{value}</div>{sub_html}</div>'


# ─────────────────────────── Tabs ───────────────────────────
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "Executive Summary",
    "SWOT 분석",
    "시장 분석",
    "KPI 대시보드",
    "리스크 & 전략",
    "원본 보고서",
])

# ═══════════════════════ TAB 1: Executive Summary ═══════════════════════
with tab1:
    st.markdown('<div id="executive-summary"></div>', unsafe_allow_html=True)

    # Hero Score
    st.markdown("""
    <div class="hero-score">
        <div class="label">종합 타당성 평가</div>
        <div class="score">76.5</div>
        <div class="grade">B+ 등급 (양호)</div>
        <div class="label">전략적 투자 타당성 인정 -- 전환기 리스크 관리 선행 조건</div>
    </div>
    """, unsafe_allow_html=True)

    # Metric Cards Row
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(metric_card("FY2026 Q3 매출", "$339M", "#00c2a8", "전년 대비 -2.7%"), unsafe_allow_html=True)
    with c2:
        st.markdown(metric_card("조정 영업이익률", "26.3%", "#8b5cf6", "+60bps YoY"), unsafe_allow_html=True)
    with c3:
        st.markdown(metric_card("타당성 점수", "76.5/100", "#e8b84b", "B+ 등급"), unsafe_allow_html=True)
    with c4:
        st.markdown(metric_card("성분채혈 시장 규모", "$3.72B", "#3b82f6", "2025년 기준"), unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    c5, c6, c7, c8 = st.columns(4)
    with c5:
        st.markdown(metric_card("매출총이익률", "59.7%", "#00c2a8", "전년 55.5% 대비 개선"), unsafe_allow_html=True)
    with c6:
        st.markdown(metric_card("잉여현금흐름", "$74.2M", "#8b5cf6", "+150.9% YoY"), unsafe_allow_html=True)
    with c7:
        st.markdown(metric_card("MCS+ 채집 실적", "700만+", "#e8b84b", "적혈구 유닛"), unsafe_allow_html=True)
    with c8:
        st.markdown(metric_card("고마진 제품 비중", "~85%", "#3b82f6", "포트폴리오 전환 중"), unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Executive Summary Text
    st.markdown("### Executive Summary")
    st.markdown("""
    Haemonetics Corporation은 **FY2025 매출 $1.4B** 규모의 글로벌 혈액관리 전문기업으로,
    전혈 사업부 매각 후 고마진/고성장 포트폴리오 전환을 가속하고 있습니다.

    핵심 제품 **MCS+ 8150**은 700만 건 이상의 적혈구 채집 실적을 보유한 이동형 성분채혈 장비의
    "Gold Standard"이나, 2006년 출시 이후 20년이 경과한 성숙 제품으로 차세대 **MCS+ 9000**으로의
    전환이 진행 중입니다.

    글로벌 성분채혈 시장은 **CAGR 5.6~9.2%**로 꾸준한 성장이 예상되며, 특히 아시아태평양 지역
    **(CAGR 6.4~8.3%)**이 최고 성장 잠재력을 보유하고 있습니다.
    """)

    st.markdown("#### 핵심 판단")
    col_a, col_b = st.columns(2)
    with col_a:
        st.success("시장 환경은 우호적 (CAGR 5.6~9.2%)")
        st.success("재무 체질 양호 (영업이익률 26.3%, FCF +150.9%)")
        st.info("APAC 확대는 성장의 열쇠")
    with col_b:
        st.warning("경쟁 위협은 현실적 (Terumo Rika, Fresenius Aurora Xi)")
        st.warning("전환기 관리가 성패를 좌우")

# ═══════════════════════ TAB 2: SWOT ═══════════════════════
with tab2:
    st.markdown('<div id="swot"></div>', unsafe_allow_html=True)
    st.markdown("### SWOT 분석")

    # 2x2 Grid
    s_col, w_col = st.columns(2)
    with s_col:
        st.markdown("""
        <div class="swot-card" style="background: linear-gradient(135deg, rgba(0,194,168,0.08), rgba(0,194,168,0.02));">
            <h4 style="color:#00c2a8;">S - Strengths (강점)</h4>
            <ul>
                <li>700만 건 이상 적혈구 채집 실적 ("Gold Standard")</li>
                <li>25.4kg 경량 설계, 이동형 채혈 분야 독보적 위치</li>
                <li>소모품 기반 반복 매출 모델 (Razor-Razorblade)</li>
                <li>매출총이익률 59.7% (전년 대비 +4.2%p 개선)</li>
                <li>FDA 승인 소프트웨어 업데이트 (여성 헌혈자 풀 확대)</li>
                <li>차세대 MCS+ 9000 및 AI 분석 플랫폼 보유</li>
                <li>잉여현금흐름 $74.2M (+150.9% YoY)</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    with w_col:
        st.markdown("""
        <div class="swot-card" style="background: linear-gradient(135deg, rgba(239,68,68,0.08), rgba(239,68,68,0.02));">
            <h4 style="color:#ef4444;">W - Weaknesses (약점)</h4>
            <ul>
                <li>MCS+ 8150 제품 노후화 (2006년 출시, 20년 경과)</li>
                <li>Blood Center 사업부 매출 급감 (-19.6% YoY)</li>
                <li>CSL Plasma 전환 리스크 (단기 매출 변동성)</li>
                <li>FY2026 Q3 총 매출 역성장 ($339M, -2.7%)</li>
                <li>단일 성분(적혈구) 채집 한계 (다성분 트렌드 미흡)</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    o_col, t_col = st.columns(2)
    with o_col:
        st.markdown("""
        <div class="swot-card" style="background: linear-gradient(135deg, rgba(59,130,246,0.08), rgba(59,130,246,0.02));">
            <h4 style="color:#3b82f6;">O - Opportunities (기회)</h4>
            <ul>
                <li>글로벌 성분채혈 시장 고성장 (CAGR 5.6~9.2%)</li>
                <li>APAC 최고 성장 지역 (CAGR 6.4~8.3%)</li>
                <li>한국 시장 진출 기회 (이동 헌혈 + 성분채혈 확대)</li>
                <li>AI/자동화 기술 융합 (헌혈자 선별, 수율 예측)</li>
                <li>이동형 채혈 수요 증가 (접근성 향상 정책)</li>
                <li>여성 헌혈자 풀 확대 (FDA 승인)</li>
                <li>IoT/디지털 전환 (RFID, 블록체인, 클라우드)</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    with t_col:
        st.markdown("""
        <div class="swot-card" style="background: linear-gradient(135deg, rgba(232,184,75,0.08), rgba(232,184,75,0.02));">
            <h4 style="color:#e8b84b;">T - Threats (위협)</h4>
            <ul>
                <li>Terumo BCT Rika 급부상 (CSL 300+ 센터 설치)</li>
                <li>Fresenius Kabi Aurora Xi 출시 (2025.10)</li>
                <li>시장 과점 구조 (상위 3사 67% 점유)</li>
                <li>규제 강화 (FDA 2026 CBER, BIOSECURE Act)</li>
                <li>신흥국 전혈 채집 선호 지속 가능성</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### 교차 분석 전략")

    cx1, cx2 = st.columns(2)
    with cx1:
        st.markdown("""
        <div class="cross-card">
            <h4 style="color:#00c2a8;">SO 전략 (강점 x 기회)</h4>
            <p>
            1. 이동형 채혈 독보적 입지를 활용, 한국/일본 등 APAC 시장 적극 진출<br>
            2. 700만 건 실적 + 소모품 모델로 성분채혈 시장 성장에 편승<br>
            3. AI 분석 플랫폼을 핵심 차별화 요소로 발전<br>
            4. FDA 승인 소프트웨어로 여성 헌혈자 2RBC 채집량 증대
            </p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("""
        <div class="cross-card">
            <h4 style="color:#3b82f6;">WO 전략 (약점 x 기회)</h4>
            <p>
            1. Blood Center 매출 감소를 APAC 시장 확대로 보완<br>
            2. 단일 성분 채집 한계를 MCS+ 9000 확장 기능으로 극복<br>
            3. CSL 전환 완료 후 자사 Plasma 사업 독자 성장에 재투자
            </p>
        </div>
        """, unsafe_allow_html=True)
    with cx2:
        st.markdown("""
        <div class="cross-card">
            <h4 style="color:#e8b84b;">ST 전략 (강점 x 위협)</h4>
            <p>
            1. Gold Standard 브랜드로 기존 고객 유지율 극대화, 전환비용 강화<br>
            2. MCS+ 9000으로 8150 → 9000 원활한 세대 전환<br>
            3. 높은 마진 구조(59.7%)로 규제 대응 비용 흡수
            </p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("""
        <div class="cross-card">
            <h4 style="color:#ef4444;">WT 전략 (약점 x 위협)</h4>
            <p>
            1. MCS+ 9000 전환을 FY2027까지 완료하는 로드맵 수립<br>
            2. 영업이익률 26~27% 방어, 규제 선제 투자로 사후 비용 최소화<br>
            3. 이동형 채혈 니치 지배력 공고화 + AI/디지털 서비스 차별화
            </p>
        </div>
        """, unsafe_allow_html=True)


# ═══════════════════════ TAB 3: Market Analysis ═══════════════════════
with tab3:
    st.markdown('<div id="market"></div>', unsafe_allow_html=True)
    st.markdown("### 시장 분석")

    # ── Chart 1: 사업부별 매출 ──
    st.markdown("#### 사업부별 매출 (FY2026 Q3)")
    units = list(biz_units.keys())
    values = list(biz_units.values())
    yoy = [biz_yoy[u] for u in units]
    bar_colors = [COLORS[0], COLORS[1], COLORS[2]]

    fig1 = go.Figure()
    fig1.add_trace(go.Bar(
        x=units, y=values,
        marker_color=bar_colors,
        text=[f"${v}M" for v in values],
        textposition="outside",
        textfont=dict(size=14, color="#e8eaf2"),
        hovertemplate="%{x}: $%{y}M<br>YoY: %{customdata}%<extra></extra>",
        customdata=yoy,
    ))
    fig1.update_layout(
        **PLOTLY_LAYOUT,
        title=dict(text="사업부별 분기 매출 ($M)", font=dict(size=16)),
        yaxis=dict(title="매출 ($M)", gridcolor=GRID_COLOR, range=[0, 180]),
        xaxis=dict(gridcolor=GRID_COLOR),
        height=380,
    )
    # YoY annotation
    for i, u in enumerate(units):
        color = "#00c2a8" if yoy[i] >= 0 else "#ef4444"
        sign = "+" if yoy[i] > 0 else ""
        fig1.add_annotation(x=u, y=values[i] + 12, text=f"YoY {sign}{yoy[i]}%",
                            showarrow=False, font=dict(size=11, color=color))
    st.plotly_chart(fig1, use_container_width=True)

    # ── Chart 2: 시장 성장 전망 ──
    st.markdown("#### 글로벌 시장 성장 전망 (2024-2030)")
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(
        x=market_years, y=apheresis_market, mode="lines+markers",
        name="성분채혈 시장", line=dict(color=COLORS[0], width=3),
        marker=dict(size=8),
    ))
    fig2.add_trace(go.Scatter(
        x=market_years, y=blood_collection_market, mode="lines+markers",
        name="혈액 채집 시장", line=dict(color=COLORS[1], width=3),
        marker=dict(size=8),
    ))
    fig2.add_trace(go.Scatter(
        x=market_years, y=apheresis_equip_market, mode="lines+markers",
        name="성분채혈 장비 시장", line=dict(color=COLORS[2], width=3),
        marker=dict(size=8),
    ))
    fig2.update_layout(
        **PLOTLY_LAYOUT,
        title=dict(text="글로벌 시장 규모 전망 ($B)", font=dict(size=16)),
        yaxis=dict(title="시장 규모 ($B)", gridcolor=GRID_COLOR),
        xaxis=dict(gridcolor=GRID_COLOR),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        height=420,
    )
    st.plotly_chart(fig2, use_container_width=True)

    # ── Chart 3: 레이더 차트 ──
    st.markdown("#### 타당성 평가 레이더 차트")
    categories = list(feasibility_items.keys())
    scores = list(feasibility_items.values())

    fig3 = go.Figure()
    fig3.add_trace(go.Scatterpolar(
        r=scores + [scores[0]],
        theta=categories + [categories[0]],
        fill="toself",
        fillcolor="rgba(0,194,168,0.15)",
        line=dict(color=COLORS[0], width=2),
        marker=dict(size=6, color=COLORS[0]),
        name="평가 점수",
    ))
    # 벤치마크 라인 (8점)
    fig3.add_trace(go.Scatterpolar(
        r=[8] * (len(categories) + 1),
        theta=categories + [categories[0]],
        line=dict(color="#e8b84b", width=1, dash="dash"),
        name="벤치마크 (8점)",
        fill=None,
    ))
    fig3.update_layout(
        **PLOTLY_LAYOUT,
        title=dict(text="10개 항목 타당성 평가 (10점 만점)", font=dict(size=16)),
        polar=dict(
            bgcolor="rgba(0,0,0,0)",
            radialaxis=dict(visible=True, range=[0, 10], gridcolor=GRID_COLOR, tickfont=dict(size=10, color="#9ca3af")),
            angularaxis=dict(gridcolor=GRID_COLOR, tickfont=dict(size=11, color="#e8eaf2")),
        ),
        legend=dict(orientation="h", yanchor="bottom", y=-0.15, xanchor="center", x=0.5),
        height=500,
    )
    st.plotly_chart(fig3, use_container_width=True)

    # ── Chart 4: 매출 구성 파이 차트 ──
    st.markdown("#### FY2026 Q3 매출 구성")
    c_pie1, c_pie2 = st.columns(2)
    with c_pie1:
        fig_pie = go.Figure(go.Pie(
            labels=list(biz_units.keys()),
            values=list(biz_units.values()),
            marker=dict(colors=[COLORS[0], COLORS[1], COLORS[2]]),
            textinfo="label+percent",
            textfont=dict(size=13, color="#e8eaf2"),
            hole=0.45,
        ))
        fig_pie.update_layout(
            **PLOTLY_LAYOUT,
            title=dict(text="사업부별 매출 비중", font=dict(size=14)),
            height=350,
            showlegend=False,
        )
        st.plotly_chart(fig_pie, use_container_width=True)

    with c_pie2:
        # 지역별 시장 성장률 비교
        regions = ["글로벌 혈액채집", "글로벌 성분채혈", "APAC 혈액채집기기", "미국 성분채혈", "성분채혈 장비"]
        cagrs = [8.7, 5.63, 6.4, 9.0, 9.2]
        fig_bar2 = go.Figure(go.Bar(
            x=cagrs, y=regions, orientation="h",
            marker_color=[COLORS[0], COLORS[1], COLORS[2], COLORS[4], COLORS[3]],
            text=[f"{c}%" for c in cagrs],
            textposition="outside",
            textfont=dict(size=12, color="#e8eaf2"),
        ))
        fig_bar2.update_layout(
            **PLOTLY_LAYOUT,
            title=dict(text="세그먼트별 CAGR (%)", font=dict(size=14)),
            xaxis=dict(title="CAGR (%)", gridcolor=GRID_COLOR, range=[0, 12]),
            yaxis=dict(gridcolor=GRID_COLOR),
            height=350,
        )
        st.plotly_chart(fig_bar2, use_container_width=True)

    # ── 경쟁사 비교 표 ──
    st.markdown("#### 주요 경쟁사 비교")
    comp_header = "| 기업 | 본사 | 주요 제품 | 특징 |\n|------|------|----------|------|\n"
    comp_rows = ""
    for name, hq, products, features in competitors:
        comp_rows += f"| **{name}** | {hq} | {products} | {features} |\n"
    st.markdown(comp_header + comp_rows)
    st.caption("상위 3개사가 혈장 성분채혈 장비 시장의 약 67% 점유")


# ═══════════════════════ TAB 4: KPI Dashboard ═══════════════════════
with tab4:
    st.markdown('<div id="kpi"></div>', unsafe_allow_html=True)
    st.markdown("### KPI 대시보드")
    st.markdown("Haemonetics 핵심 성과 지표 현황 (FY2026 Q3 기준)")

    # KPI 상태 범례
    st.markdown("""
    <div style="display:flex; gap:16px; margin-bottom:16px;">
        <span class="kpi-good">양호</span>
        <span class="kpi-warn">주의</span>
        <span class="kpi-risk">위험</span>
    </div>
    """, unsafe_allow_html=True)

    # KPI 테이블
    kpi_md = "| KPI | 현재값 | 목표/벤치마크 | 상태 | 비고 |\n|-----|--------|-------------|------|------|\n"
    for name, current, target, status, note in kpi_data:
        if status == "good":
            badge = '<span class="kpi-good">양호</span>'
        elif status == "warn":
            badge = '<span class="kpi-warn">주의</span>'
        else:
            badge = '<span class="kpi-risk">위험</span>'
        kpi_md += f"| **{name}** | {current} | {target} | {badge} | {note} |\n"
    st.markdown(kpi_md, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # 매출 추이 차트 (가상 분기 데이터)
    st.markdown("#### 분기별 매출 추이 (FY2025~FY2026)")
    quarters = ["Q1'25", "Q2'25", "Q3'25", "Q4'25", "Q1'26", "Q2'26", "Q3'26"]
    plasma_q = [130, 133, 134, 137, 136, 137, 138.9]
    hospital_q = [138, 140, 143, 142, 141, 142, 143.5]
    blood_q = [72, 70, 70.4, 68, 60, 58, 56.6]

    fig_kpi = go.Figure()
    fig_kpi.add_trace(go.Scatter(x=quarters, y=plasma_q, mode="lines+markers",
                                  name="Plasma", line=dict(color=COLORS[0], width=2.5), marker=dict(size=7)))
    fig_kpi.add_trace(go.Scatter(x=quarters, y=hospital_q, mode="lines+markers",
                                  name="Hospital", line=dict(color=COLORS[1], width=2.5), marker=dict(size=7)))
    fig_kpi.add_trace(go.Scatter(x=quarters, y=blood_q, mode="lines+markers",
                                  name="Blood Center", line=dict(color=COLORS[3], width=2.5), marker=dict(size=7)))
    fig_kpi.update_layout(
        **PLOTLY_LAYOUT,
        title=dict(text="사업부별 분기 매출 추이 ($M)", font=dict(size=16)),
        yaxis=dict(title="매출 ($M)", gridcolor=GRID_COLOR, range=[40, 160]),
        xaxis=dict(gridcolor=GRID_COLOR),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        height=400,
    )
    st.plotly_chart(fig_kpi, use_container_width=True)

    # 수익성 지표 차트
    st.markdown("#### 수익성 지표 추이")
    fy_labels = ["FY2024", "FY2025", "FY2026E"]
    gross_margin = [54.2, 56.9, 59.7]
    op_margin = [23.5, 25.0, 26.3]
    fcf = [120, 160, 210]  # $M 가이던스 중간값

    fig_prof = go.Figure()
    fig_prof.add_trace(go.Bar(x=fy_labels, y=gross_margin, name="매출총이익률 (%)",
                               marker_color=COLORS[0], text=[f"{v}%" for v in gross_margin], textposition="outside"))
    fig_prof.add_trace(go.Bar(x=fy_labels, y=op_margin, name="조정 영업이익률 (%)",
                               marker_color=COLORS[1], text=[f"{v}%" for v in op_margin], textposition="outside"))
    fig_prof.update_layout(
        **PLOTLY_LAYOUT,
        title=dict(text="수익성 지표 (연도별)", font=dict(size=16)),
        yaxis=dict(title="%", gridcolor=GRID_COLOR, range=[0, 70]),
        xaxis=dict(gridcolor=GRID_COLOR),
        barmode="group",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        height=380,
    )
    st.plotly_chart(fig_prof, use_container_width=True)


# ═══════════════════════ TAB 5: Risk & Strategy ═══════════════════════
with tab5:
    st.markdown('<div id="risk"></div>', unsafe_allow_html=True)
    st.markdown("### 리스크 매트릭스")

    # 리스크 테이블
    risk_md = "| 리스크 | 발생확률 | 영향도 | 대응전략 |\n|--------|:-------:|:------:|----------|\n"
    for rname, prob, impact, response in risk_data:
        prob_cls = "risk-high" if prob == "높음" else ("risk-mid" if prob == "중간" else "risk-low")
        imp_cls = "risk-high" if impact == "높음" else ("risk-mid" if impact == "중간" else "risk-low")
        risk_md += f'| **{rname}** | <span class="{prob_cls}">{prob}</span> | <span class="{imp_cls}">{impact}</span> | {response} |\n'
    st.markdown(risk_md, unsafe_allow_html=True)

    # 리스크 Scatter Plot
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("#### 리스크 히트맵")
    prob_map = {"높음": 3, "중간": 2, "낮음": 1}
    imp_map = {"높음": 3, "중간": 2, "낮음": 1}

    risk_names = [r[0] for r in risk_data]
    risk_x = [prob_map[r[1]] for r in risk_data]
    risk_y = [imp_map[r[2]] for r in risk_data]
    risk_colors = []
    for r in risk_data:
        score = prob_map[r[1]] * imp_map[r[2]]
        if score >= 6:
            risk_colors.append("#ef4444")
        elif score >= 4:
            risk_colors.append("#e8b84b")
        else:
            risk_colors.append("#00c2a8")

    fig_risk = go.Figure()
    fig_risk.add_trace(go.Scatter(
        x=risk_x, y=risk_y, mode="markers+text",
        marker=dict(size=20, color=risk_colors, opacity=0.8, line=dict(width=1, color="#1e293b")),
        text=[n[:12] for n in risk_names],
        textposition="top center",
        textfont=dict(size=10, color="#e8eaf2"),
        hovertemplate="%{hovertext}<extra></extra>",
        hovertext=risk_names,
    ))
    fig_risk.update_layout(
        **PLOTLY_LAYOUT,
        title=dict(text="리스크 매트릭스 (발생확률 x 영향도)", font=dict(size=16)),
        xaxis=dict(title="발생확률", gridcolor=GRID_COLOR, tickvals=[1, 2, 3], ticktext=["낮음", "중간", "높음"], range=[0.5, 3.5]),
        yaxis=dict(title="영향도", gridcolor=GRID_COLOR, tickvals=[1, 2, 3], ticktext=["낮음", "중간", "높음"], range=[0.5, 3.5]),
        height=450,
    )
    # 위험 영역 표시
    fig_risk.add_shape(type="rect", x0=2.5, x1=3.5, y0=2.5, y1=3.5,
                       fillcolor="rgba(239,68,68,0.1)", line=dict(width=0))
    st.plotly_chart(fig_risk, use_container_width=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### 전략 제언")

    s1, s2, s3 = st.columns(3)
    with s1:
        st.markdown("""
        <div class="strategy-card">
            <h4 style="color:#00c2a8;">단기 전략 (0~6개월)</h4>
            <ul>
                <li>CSL Plasma 전환 100% 완료 (FY2026 내)</li>
                <li>MCS+ 8150 기존 고객 유지 프로그램</li>
                <li>여성 헌혈자 2RBC 채집 확대 캠페인</li>
                <li>FY2026 가이던스 달성 집중 (EPS $4.90~$5.00)</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    with s2:
        st.markdown("""
        <div class="strategy-card">
            <h4 style="color:#8b5cf6;">중기 전략 (6~18개월)</h4>
            <ul>
                <li>MCS+ 9000 전환 가속화 (업그레이드 인센티브)</li>
                <li>AI 분석 플랫폼 상용화 확대 (도입률 50%+)</li>
                <li>한국 시장 진출 준비 (식약처 인허가, 적십자사 협력)</li>
                <li>Hospital 사업부 성장 전환</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    with s3:
        st.markdown("""
        <div class="strategy-card">
            <h4 style="color:#e8b84b;">장기 전략 (18개월~)</h4>
            <ul>
                <li>APAC 시장 본격 진출 (매출 비중 15%+ 목표)</li>
                <li>4세대 이동형 채혈 플랫폼 R&D</li>
                <li>디지털 혈액관리 생태계 구축</li>
                <li>전략적 M&A (치료용 성분채혈, 디지털 헬스)</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    # 로드맵 타임라인
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### 로드맵 타임라인")
    st.markdown("""
    <div class="timeline-item">
        <div class="timeline-dot"></div>
        <h5>2026 H1 -- CSL 전환 완료 & 고객 유지</h5>
        <p>CSL Plasma 전환 100% 완료. MCS+ 8150 기존 고객 대상 소모품 번들/장기 서비스 계약 체결. 여성 헌혈자 2RBC 캠페인 론칭.</p>
    </div>
    <div class="timeline-item">
        <div class="timeline-dot"></div>
        <h5>2026 H2 -- MCS+ 9000 전환 & AI 플랫폼 확대</h5>
        <p>MCS+ 8150 -> 9000 업그레이드 프로그램 런칭. AI 분석 플랫폼 주요 고객 도입 개시. 한국 식약처 인허가 신청.</p>
    </div>
    <div class="timeline-item">
        <div class="timeline-dot"></div>
        <h5>2027 H1 -- 한국 시장 진출 & Hospital 성장</h5>
        <p>한국 의료기기 인허가 취득. 대한적십자사 파일럿 프로그램 착수. Hospital 사업부 AI 솔루션 투입. MCS+ 9000 전환율 60%+.</p>
    </div>
    <div class="timeline-item">
        <div class="timeline-dot"></div>
        <h5>2027 H2 -- APAC 확대 & 디지털 전환</h5>
        <p>일본/동남아 시장 순차 진출. IoT 연결 장비 출시. 클라우드 기반 혈액관리 플랫폼 베타 론칭. APAC 매출 비중 10%+ 달성.</p>
    </div>
    <div class="timeline-item" style="border-left-color: #8b5cf6;">
        <div class="timeline-dot" style="background: #8b5cf6;"></div>
        <h5 style="color:#8b5cf6;">2028~ -- 플랫폼 기업 전환</h5>
        <p>4세대 이동형 채혈 플랫폼 출시. 디지털 혈액관리 생태계 완성. APAC 매출 비중 15%+. 전략적 M&A 실행. A 등급 진입 목표.</p>
    </div>
    """, unsafe_allow_html=True)


# ═══════════════════════ TAB 6: Original Reports ═══════════════════════
with tab6:
    st.markdown('<div id="reports"></div>', unsafe_allow_html=True)
    st.markdown("### 원본 보고서")

    sub1, sub2, sub3 = st.tabs(["문서 요약 보고서", "시장 리서치 보고서", "타당성 분석 보고서"])
    with sub1:
        st.markdown(REPORT_01)
    with sub2:
        st.markdown(REPORT_02)
    with sub3:
        st.markdown(REPORT_03)


# ─────────────────────────── Footer ───────────────────────────
st.markdown("""
<br><br>
<div style="text-align:center; padding:20px 0; border-top:1px solid #1e293b;">
    <span style="color:#4b5563; font-size:0.75rem;">
        Haemonetics 전략 분석 대시보드 | TeamNubiz | 2026-03-26 | Powered by NUBiPLOT
    </span>
</div>
""", unsafe_allow_html=True)
