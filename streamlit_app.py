import streamlit as st
import io
from datetime import datetime

if 'notes' not in st.session_state:
    st.session_state.notes = {}
if 'current_title' not in st.session_state:
    st.session_state.current_title = ''
if 'current_content' not in st.session_state:
    st.session_state.current_content = ''

st.title("🎈 메모장")

col_main, col_sidebar = st.columns([3,1])
with col_main:
    title = st.text_input("제목", value=st.session_state.current_title)
    content = st.text_area("내용", value=st.session_state.current_content, height=300)
    save_col, download_col = st.columns([1,1])
    with save_col:
        if st.button("저장"):
            t = title.strip() or f"무제_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            st.session_state.notes[t] = content
            st.session_state.current_title = t
            st.session_state.current_content = content
            st.success("저장되었습니다")
    with download_col:
        if st.button("다운로드 (.txt)"):
            t = title.strip() or "note"
            data = content.encode('utf-8')
            b = io.BytesIO(data)
            st.download_button("다운로드", b, file_name=f"{t}.txt", mime="text/plain")

with col_sidebar:
    st.write("### 저장된 메모")
    note_titles = list(st.session_state.notes.keys())
    selected = st.selectbox("선택", [""] + note_titles, index=0)
    if st.button("불러오기"):
        if selected:
            st.session_state.current_title = selected
            st.session_state.current_content = st.session_state.notes[selected]
            st.experimental_rerun()
    if st.button("삭제"):
        if selected and selected in st.session_state.notes:
            del st.session_state.notes[selected]
            st.session_state.current_title = ''
            st.session_state.current_content = ''
            st.experimental_rerun()
    if st.button("새 메모"):
        st.session_state.current_title = ''
        st.session_state.current_content = ''
        st.experimental_rerun()

st.markdown("---")
st.subheader("미리보기")
if st.session_state.current_title:
    st.write(f"**{st.session_state.current_title}**")
st.write(st.session_state.current_content)
