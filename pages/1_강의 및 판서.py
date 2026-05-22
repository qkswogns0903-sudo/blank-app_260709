import io

import streamlit as st
from PIL import Image
from streamlit_drawable_canvas import st_canvas

st.title("1. 강의 및 판서")

st.write(
    "### 손글씨 판서와 타이핑 판서를 모두 지원하는 강의 판서 페이지입니다.
"
    "윈도우 그림판 스타일의 간단한 손글씨 판서와 제목/본문, 시청각 자료를 함께 넣을 수 있는 타이핑 판서를 제공합니다."
)

tabs = st.tabs(["🖌 손글씨 판서", "⌨️ 타이핑 판서"])

with tabs[0]:
    st.header("손글씨 판서")
    st.write("그림판 스타일로 간단한 필기와 도형을 그릴 수 있습니다.")

    tool = st.selectbox("도구 선택", ["freedraw", "line", "rect", "circle", "transform", "eraser"])
    stroke_width = st.slider("선 굵기", min_value=1, max_value=25, value=4)
    stroke_color = st.color_picker("선 색상", "#000000")
    bg_color = st.color_picker("배경 색상", "#FFFFFF")

    if tool == "eraser":
        stroke_color = bg_color
        draw_mode = "freedraw"
    else:
        draw_mode = tool

    canvas_result = st_canvas(
        fill_color="rgba(255, 255, 255, 0.0)",
        stroke_width=stroke_width,
        stroke_color=stroke_color,
        background_color=bg_color,
        update_streamlit=True,
        height=450,
        width=800,
        drawing_mode=draw_mode,
        key="canvas",
    )

    if canvas_result.image_data is not None:
        image = Image.fromarray(canvas_result.image_data.astype("uint8"))
        buffer = io.BytesIO()
        image.save(buffer, format="PNG")
        buffer.seek(0)

        st.download_button(
            "그림 저장하기 (.png)",
            data=buffer,
            file_name="handwriting_board.png",
            mime="image/png",
        )

    st.markdown("---")
    st.subheader("간단 설명")
    st.write(
        "- **freedraw**: 자유롭게 손글씨 또는 그림을 그립니다.
"
        "- **line** / **rect** / **circle**: 직선, 사각형, 원 도형을 그립니다.
"
        "- **transform**: 그린 요소를 이동/크기 조정할 수 있습니다.
"
        "- **eraser**: 지우개처럼 배경 색상으로 덮어씁니다."
    )

with tabs[1]:
    st.header("타이핑 판서")
    st.write("제목과 본문을 작성하고 시청각 자료를 함께 배치할 수 있습니다.")

    title = st.text_input("제목 입력", value="")
    body = st.text_area("본문 입력", value="", height=220)

    st.subheader("시청각 자료 추가")
    with st.expander("자료 추가 옵션", expanded=True):
        image_file = st.file_uploader("이미지 업로드", type=["png", "jpg", "jpeg"], key="image_uploader")
        image_url = st.text_input("이미지 URL")
        video_url = st.text_input("동영상 URL")
        link_url = st.text_input("웹 링크")

        col1, col2 = st.columns(2)
        with col1:
            if st.button("이미지 미리보기", key="preview_image"):
                if image_file is not None:
                    st.image(Image.open(image_file), caption="업로드된 이미지", use_column_width=True)
                elif image_url:
                    st.image(image_url, caption="이미지 URL", use_column_width=True)
                else:
                    st.warning("이미지 파일 또는 이미지 URL을 입력하세요.")
        with col2:
            if st.button("동영상 재생", key="preview_video"):
                if video_url:
                    st.video(video_url)
                else:
                    st.warning("동영상 URL을 입력하세요.")

    st.markdown("---")
    st.subheader("미리보기")
    if title:
        st.markdown(f"### {title}")
    if body:
        st.write(body)
    else:
        st.info("본문 내용을 입력하면 미리보기가 표시됩니다.")

    if image_file is not None:
        st.image(Image.open(image_file), caption="업로드된 이미지", use_column_width=True)
    elif image_url:
        st.image(image_url, caption="이미지 URL", use_column_width=True)

    if video_url:
        st.video(video_url)

    if link_url:
        st.markdown(f"[링크 열기]({link_url})")
