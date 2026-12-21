
import time
import streamlit as st

st.title("⏱️ เกมเติมศัพท์จับเวลา")

# 1. กำหนดค่าเริ่มต้น
for i in range(1, 11):
    if f"ans{i}_val" not in st.session_state:
        st.session_state[f"ans{i}_val"] = ""

# 2. ฟังก์ชันเริ่มเกมใหม่
def reset_game():
    for i in range(1, 11):
        st.session_state[f"ans{i}_val"] = ""

    st.session_state.start = time.time()
    st.session_state.is_ended = False

# 3. ฟังก์ชันแสดงผลคะแนน
@st.dialog("📊 สรุปผลการเล่นเกม")
def show_result_dialog(answers):
    st.balloons()

    correct_answers = [
        "apple", "fish", "banana", "orange", "lemon",
        "pen", "ruler", "books", "scissors", "key"
    ]

    score = 0

    for i in range(10):
        user_answer = answers[i].strip().lower()

        if user_answer == correct_answers[i]:
            st.success(f"✅ ข้อ {i+1}: ถูกต้อง")
            score += 1
        else:
            st.error(
                f"❌ ข้อ {i+1}: ยังไม่ถูกต้อง "
                f"(คุณตอบ '{user_answer}')"
            )

    st.info(f"🏆 ได้คะแนนรวม: {score}/10 คะแนน")

    if score == 10:
        st.success("🎉 You win!")
    else:
        st.error("💀 You lose!")

# 4. ปุ่มเริ่มเกม
st.button("🎮 เริ่มเล่นเกม", on_click=reset_game)

# 5. แถบแสดงเวลานับถอยหลัง
if "start" in st.session_state and not st.session_state.get("is_ended", False):

    time_left = int(90 - (time.time() - st.session_state.start))

    if time_left > 0:
        st.error(f"⏳ เหลือเวลา: {time_left} วินาที")
    else:
        st.session_state.is_ended = True
        st.rerun()

st.divider()

# 6. ช่องรับคำตอบ 10 ข้อ

ans1 = st.text_input(
    "ข้อ 1: An `a _ _ l e` a day keeps the doctor away. 🍎",
    value=st.session_state.ans1_val
)

ans2 = st.text_input(
    "ข้อ 2: Cats love to eat `f _ s h`. 🐟",
    value=st.session_state.ans2_val
)

ans3 = st.text_input(
    "ข้อ 3: Monkeys love to eat `b _ _ _ _ _`. 🍌",
    value=st.session_state.ans3_val
)

ans4 = st.text_input(
    "ข้อ 4: I drink a glass of `o _ _ _ _ _` juice. 🍊",
    value=st.session_state.ans4_val
)

ans5 = st.text_input(
    "ข้อ 5: A yellow and sour fruit is a `l _ _ _ _`. 🍋",
    value=st.session_state.ans5_val
)

ans6 = st.text_input(
    "ข้อ 6: I use a `p _ _` to write. 🖊️",
    value=st.session_state.ans6_val
)

ans7 = st.text_input(
    "ข้อ 7: I use a `r _ _ _ _` to draw straight lines. 📏",
    value=st.session_state.ans7_val
)

ans8 = st.text_input(
    "ข้อ 8: Students read `b _ _ _ _` at school. 📚",
    value=st.session_state.ans8_val
)

ans9 = st.text_input(
    "ข้อ 9: I use `s _ _ _ _ _ _ _` to cut paper. ✂️",
    value=st.session_state.ans9_val
)

ans10 = st.text_input(
    "ข้อ 10: I use a `k _ _` to open the door. 🔑",
    value=st.session_state.ans10_val
)

# 7. อัปเดตคำตอบ
answers = [
    ans1, ans2, ans3, ans4, ans5,
    ans6, ans7, ans8, ans9, ans10
]

for i in range(1, 11):
    st.session_state[f"ans{i}_val"] = answers[i-1]

# 8. ปุ่มส่งคำตอบ
if "start" in st.session_state and not st.session_state.get("is_ended", False):

    if st.button("📥 ส่งคำตอบ"):
        st.session_state.is_ended = True
        st.rerun()

    time.sleep(1)
    st.rerun()

# 9. แสดงผลลัพธ์
if st.session_state.get("is_ended", False):
    show_result_dialog(answers)

st.divider()

st.write("นายธนภัทร บารมี เลขที่ 25 ม.4/5")
