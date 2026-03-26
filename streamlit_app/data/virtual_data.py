"""
Haemonetics 가상 데이터 모듈
보고서에서 추출한 실제 수치 기반 데이터 정의
"""

# 타당성 평가 항목 (10점 만점)
FEASIBILITY_SCORES = {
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

TOTAL_SCORE = 76.5
GRADE = "B+"

# 사업부별 매출 (FY2026 Q3, $M)
BIZ_UNITS = {
    "Plasma": {"revenue": 138.9, "yoy": 3.5},
    "Hospital": {"revenue": 143.5, "yoy": 0.0},
    "Blood Center": {"revenue": 56.6, "yoy": -19.6},
}

# 재무 지표
FINANCIALS = {
    "total_revenue_fy2025": 1400,  # $M
    "q3_revenue": 339,  # $M
    "q3_revenue_yoy": -2.7,  # %
    "gross_margin": 59.7,  # %
    "adj_operating_margin": 26.3,  # %
    "adj_eps_q3": 1.31,
    "adj_eps_guidance": "4.90~5.00",
    "fcf_q3": 74.2,  # $M
    "fcf_yoy": 150.9,  # %
    "fcf_guidance": "200~220",  # $M
    "organic_growth": "8~10",  # %
    "high_margin_pct": 85,  # %
}

# 글로벌 시장 데이터 ($B)
MARKET_DATA = {
    "apheresis": {"2025": 3.72, "2030": 4.89, "cagr": "5.63~8.0%"},
    "blood_collection": {"2024": 3.73, "2030": 6.71, "cagr": "8.7%"},
    "blood_collection_devices": {"2025": 9.13, "2030": 13.02, "cagr": "7.4%"},
    "apheresis_equipment": {"2023": 2.90, "2030": 5.35, "cagr": "9.2%"},
    "apac_devices": {"2022": 2.02, "2030": 3.31, "cagr": "6.4%"},
    "us_apheresis": {"2025": 0.275, "2035": 0.670, "cagr": "9.0%"},
}

# 경쟁사 정보
COMPETITORS = [
    {"name": "Terumo BCT", "hq": "일본", "products": "Trima Accel, Spectra Optia, Rika",
     "note": "시장 선도, Rika는 차세대 혈장 채집 플랫폼"},
    {"name": "Fresenius Kabi", "hq": "독일", "products": "Fenwal Aurora, Aurora Xi",
     "note": "혈액 채집 기기 시장 선도, 2025.10 신규 장비"},
    {"name": "Grifols", "hq": "스페인", "products": "혈장 분획 제품군",
     "note": "유럽 백혈구감소 시장 주요 기업"},
    {"name": "Baxter International", "hq": "미국", "products": "혈장 채집 장비",
     "note": "다각화된 의료기기 포트폴리오"},
    {"name": "Macopharma", "hq": "프랑스", "products": "혈액가방/채혈 소모품",
     "note": "소모품 중심 경쟁사"},
    {"name": "Asahi Kasei Medical", "hq": "일본", "products": "치료용 성분채혈 장비",
     "note": "치료용 아페레시스 특화"},
]

# MCS+ 8150 제품 정보
PRODUCT_INFO = {
    "name": "MCS+ 8150",
    "type": "Mobile Collection System",
    "weight_lbs": 56,
    "weight_kg": 25.4,
    "collections": "700만+",
    "market_years": "2006~현재",
    "next_gen": "MCS+ 9000",
}
