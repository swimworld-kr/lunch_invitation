import streamlit as st
from datetime import date, time

st.set_page_config(
    page_title="점심 식사 초대장 🍽️",
    page_icon="🍋",
    layout="centered"
)

# =====================
# 고정 정보
# =====================
NAME = "박연정"
LOCATION = "레몬그라스타이"
LUNCH_DATE = date(2026, 1, 28)
LUNCH_TIME = time(13, 0)

# =====================
# 레몬그라스 테마 CSS
# =====================
st.markdown("""
<style>
body {
    background-color: #f7fff5;
}
.invite-card {
    background: linear-gradient(135deg, #eaffea, #f6fff0);
    padding: 32px;
    border-radius: 22px;
    text-align: center;

    /* 🍋 라임 테두리 */
    border: 1.5px solid #b7e27a;

    /* 은은한 그림자 + 라임 글로우 */
    box-shadow:
        0 8px 20px rgba(80, 140, 80, 0.15),
        0 0 0 2px rgba(183, 226, 122, 0.25);
}
.invite-title {
    color: #2f7d32;
    margin-bottom: 12px;
}
.invite-text {
    font-size: 18px;
    line-height: 1.7;
    color: #2e2e2e;
}
.center-button {
    display: flex;
    justify-content: center;
}
</style>
""", unsafe_allow_html=True)

# =====================
# 제목
# =====================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Noto+Sans+KR:wght@400;500&display=swap');
</style>

<div style="text-align:center; margin-bottom:18px;">
    <h1 style="
        font-family: 'Playfair Display', serif;
        font-size:44px;
        font-weight:700;
        letter-spacing:-0.5px;
        color:#2e7d32;
        margin-bottom:8px;
    ">
        🍋 노동자라인 점심 식사 초대장 🍋
    </h1>
    <p style="
        font-family: 'Noto Sans KR', sans-serif;
        font-size:15px;
        font-weight:500;
        color:#6fa86f;
        letter-spacing:0.4px;
        margin-top:0;
    ">
        ※ 주의 : 30대만 입장 가능
    </p>
</div>
""", unsafe_allow_html=True)



st.write("")

# 이미지
st.image(
    "gatsby.jpg",
    width=700
)

st.write("")

# =====================
# 접힘 상태 관리
# =====================
if "show_invite" not in st.session_state:
    st.session_state.show_invite = False

# =====================
# 중앙 참석 버튼
# =====================
col_left, col_center, col_right = st.columns([2, 1, 2])

with col_center:
    if st.button("🙋‍♀️ 참석합니다"):
        st.session_state.show_invite = not st.session_state.show_invite

st.write("")

# =====================
# 초대장 (접힘 / 펼침)
# =====================
if st.session_state.show_invite:
    st.markdown(
        f"""
        <div class="invite-card">
            <h2 class="invite-title">📨 초대장</h2>
            <p class="invite-text">
                <b>{NAME}</b> 님을<br><br>
                🗓️ <b>{LUNCH_DATE.strftime('%Y년 %m월 %d일')}</b><br>
                ⏰ <b>{LUNCH_TIME.strftime('%H:%M')}</b><br>
                📍 <b>{LOCATION}</b><br><br>
                상큼한 레몬그라스 향처럼<br>
                기분 좋은 점심 시간 함께해요 🍜🍋
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
