import streamlit as st
import math

# ==========================================
# 1단계: UI 디자인 (파스텔 톤 분위기 만들기)
# ==========================================
st.set_page_config(page_title="이환 호감도 계산기", layout="centered")
st.markdown("""
<style>
.stApp {
    background-color: #FDF6F5; /* 연한 파스텔 톤 배경 */
}
.plus-sign {
    font-size: 30px;
    font-weight: bold;
    color: #FFB6C1;
    text-align: center;
    margin-top: 30px;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# 2단계: 데이터 저장 (정확한 레벨별 진입 누적치 기준표)
# ==========================================
# 한결이가 올려준 사진 표를 바탕으로, 각 레벨에 딱 진입했을 때 깔고 가는 '기본 누적 호감도 수치'야.
BASE_AFFINITY = {
    1: 0,       # 1레벨 시작점
    2: 500,     # 2레벨 시작점 (1레벨 500 채움)
    3: 1500,    # 3레벨 시작점 (2레벨 1000 채움)
    4: 3500,    # 4레벨 시작점
    5: 7000,    # 5레벨 시작점
    6: 12000,   # 6레벨 시작점
    7: 19000,   # 7레벨 시작점
    8: 28000,   # 8레벨 시작점
    9: 40000,   # 9레벨 시작점
    10: 56000   # 10레벨 달성 완료!
}
MAX_AFFINITY = 56000

# 브라우저의 건망증을 치료해 줄 바구니 세팅
if 'page' not in st.session_state:
    st.session_state.page = 1
if 'level' not in st.session_state:
    st.session_state.level = 1
if 'current_val' not in st.session_state:
    st.session_state.current_val = 0
if 'selected_char' not in st.session_state:
    st.session_state.selected_char = ""

# 화면 이동 징검다리 함수
def go_to_page2(char_name):
    st.session_state.selected_char = char_name
    st.session_state.page = 2

# ==========================================
# 3단계: 첫 번째 화면 (정보 입력 및 캐릭터 선택)
# ==========================================
if st.session_state.page == 1:
    st.markdown("<h2 style='text-align: center;'>안녕하세요. 당신의 호감도는 얼마인가요? 🌸</h2>", unsafe_allow_html=True)
    st.write("---")
    
    col1, col2 = st.columns(2)
    with col1:
        st.session_state.level = st.number_input("레벨 (1~9)", min_value=1, max_value=9, value=st.session_state.level)
    with col2:
        st.session_state.current_val = st.number_input("현재 호감도 수치", min_value=0, value=st.session_state.current_val)
    
    st.write("---")
    st.markdown("<h4 style='text-align: center;'>캐릭터를 선택해주세요</h4>", unsafe_allow_html=True)
    
    char_col1, char_col2, char_col3 = st.columns(3)
    with char_col1:
        if st.button("🐰 캐릭터 A", use_container_width=True):
            go_to_page2("캐릭터 A")
    with char_col2:
        if st.button("🦊 캐릭터 B", use_container_width=True):
            go_to_page2("캐릭터 B")
    with char_col3:
        if st.button("🐱 캐릭터 C", use_container_width=True):
            go_to_page2("캐릭터 C")

# ==========================================
# 4단계: 두 번째 화면 (수치 계산 및 결과 도출)
# ==========================================
elif st.session_state.page == 2:
    level = st.session_state.level
    cur_val = st.session_state.current_val
    char_name = st.session_state.selected_char
    
    # 현재 진짜 누적 호감도 계산 (예: 2레벨 200수치면 500 + 200 = 700)
    total_current = BASE_AFFINITY[level] + cur_val
    next_level_max = BASE_AFFINITY.get(level + 1, MAX_AFFINITY) - BASE_AFFINITY[level]
    
    st.markdown(f"### {char_name} 프로필")
    st.markdown(f"**Lv {level}** &nbsp; ({cur_val} / {next_level_max})")
    st.write("---")
    
    # 일일 선물 선택 UI
    st.markdown("#### 🎁 일일 선물 선택 (최대 3개)")
    gift_options = [50, 100, 200, 400]
    
    g_col1, g_col2, g_col3 = st.columns(3)
    with g_col1:
        gift1 = st.selectbox("선물 1", gift_options, index=0)
    with g_col2:
        gift2 = st.selectbox("선물 2", gift_options, index=0)
    with g_col3:
        gift3 = st.selectbox("선물 3", gift_options, index=0)
        
    st.write("---")
    
    # 특별 선물 및 데이트 UI
    st.markdown("#### ✨ 특별 선물 및 데이트 (1회성 / 무한대)")
    sp_col1, plus1, sp_col2, plus2, sp_col3, plus3, date_col = st.columns([2, 0.5, 2, 0.5, 2, 0.5, 2])
    
    with sp_col1:
        sp_400 = st.number_input("특별 400 (무한)", min_value=0, value=0)
    with plus1:
        st.markdown('<div class="plus-sign">➕</div>', unsafe_allow_html=True)
        
    with sp_col2:
        sp_2000 = st.number_input("특별 2000 (무한)", min_value=0, value=0)
    with plus2:
        st.markdown('<div class="plus-sign">➕</div>', unsafe_allow_html=True)
        
    with sp_col3:
        sp_paid_2000 = st.number_input("특별 유료 2000", min_value=0, value=0)
        if sp_paid_2000 > 0:
            st.caption(f"💎 필요 상석: {sp_paid_2000 * 390}개")
    with plus3:
        st.markdown('<div class="plus-sign">➕</div>', unsafe_allow_html=True)
        
    with date_col:
        st.markdown("<br>", unsafe_allow_html=True)
        do_date = st.checkbox("데이트 (+200)")

    st.write("---")
    
    # ==========================================
    # 5단계: ★수정된 핵심 보너스 시뮬레이션 로직★
    # ==========================================
    # 1. 먼저 입력한 일회성 특별 선물의 총합을 구하기
    special_total = (sp_400 * 400) + (sp_2000 * 2000) + (sp_paid_2000 * 2000)
    
    # [새 규칙 반영] 현재 입력한 시작 레벨이 9레벨 전(1~8레벨)이라면 특별 선물에도 +5% 버프 적용!
    if level < 9:
        special_total = special_total * 1.05
        
    # 특별 선물을 먼저 먹인 상태의 총 누적 호감도 수치
    simulated_total = total_current + special_total
    
    # 2. 하루하루 날짜를 시뮬레이션 돌리며 목표치(56,000)까지 채우기
    days_needed = 0
    max_days_limit = 10000 # 혹시 모를 무한 루프를 막기 위한 안전장치야
    
    while simulated_total < MAX_AFFINITY and days_needed < max_days_limit:
        days_needed += 1
        
        # 현재 누적 수치로 '오늘 기준의 실시간 레벨' 역산하기
        current_lvl = 1
        for lvl in range(1, 10):
            if simulated_total >= BASE_AFFINITY[lvl + 1]:
                current_lvl = lvl + 1
            else:
                break
                
        # [새 규칙 반영] 오늘 판정된 실시간 레벨이 9레벨 전(1~8레벨)이면 일일 선물에 +5% 버프!
        if current_lvl < 9:
            day_gifts = (gift1 + gift2 + gift3) * 1.05
        else:
            day_gifts = (gift1 + gift2 + gift3)
            
        # 데이트 수치는 선물 보너스와 별개로 하루 200 고정 합산
        day_date = 200 if do_date else 0
        daily_total = day_gifts + day_date
        
        # 만약 유저가 아무것도 선택 안 해서 하루 획득량이 0이면 계산 불가 처리
        if daily_total <= 0:
            days_needed = float('inf')
            break
            
        simulated_total += daily_total

    # 3. 결과 화면에 이쁘게 뿌려주기
    st.markdown("### 📊 계산 결과")
    
    if simulated_total >= MAX_AFFINITY and days_needed == 0:
        st.success("🎉 일회성 특별 선물만 먹여도 즉시 10레벨에 도달할 수 있어!")
    elif days_needed == float('inf'):
        st.error("일일 획득 수치(선물 또는 데이트)를 최소 하나 이상 선택해줘!")
    else:
        st.info(f"⏳ 10레벨까지 딱 **{days_needed}일** 걸릴 예정이야!")
        
        # 현재 수치에서 특별선물로 오른 분량을 뺀 진짜 최종 남은 요구량 안내
        remaining_after_special = max(0, MAX_AFFINITY - (total_current + special_total))
        st.write(f"*(특별 선물 적용 후 남은 필요 수치: {int(remaining_after_special)} / 9레벨 돌입 전까지 선물 수치 +5% 적용 완료)*")
            
    if sp_paid_2000 > 0:
        st.warning(f"💰 유료 특별 선물을 사기 위해 필요한 총 상석: **{sp_paid_2000 * 390}개**")

    st.write("---")
    if st.button("⬅️ 처음으로 돌아가기"):
        st.session_state.page = 1
        st.rerun()