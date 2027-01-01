import streamlit as st
import tempfile
import os
import sys
from PIL import Image

PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

sys.path.insert(0, PROJECT_ROOT)

from backend.detector import detect_image, detect_video
from event_engine.event_manager import get_events

st.set_page_config(
    page_title="Smart Campus AI",
    page_icon="🎓",
    layout="wide"
)
# Custom CSS
st.markdown("""
<style>

.main {
    background-color: #f8fafc;
}

.title {
    text-align:center;
    font-size:45px;
    font-weight:bold;
    color:#2563eb;
}

.subtitle {
    text-align:center;
    color:#64748b;
    margin-bottom:20px;
}

.card {
    padding:20px;
    border-radius:15px;
    background:white;
    box-shadow:0px 4px 15px rgba(0,0,0,0.1);
}

</style>
""", unsafe_allow_html=True)

st.markdown(
    "<div class='title'>🎓 Smart Campus AI</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>AI Powered Campus Monitoring System</div>",
    unsafe_allow_html=True
)

# Sidebar
with st.sidebar:

    st.image(
        "https://cdn-icons-png.flaticon.com/512/3135/3135755.png",
        width=120
    )

    st.title("Navigation")

    st.success("YOLOv8 Active")

    st.markdown("---")

    st.write("Version 1.0")

# Metrics
c1, c2, c3 = st.columns(3)

with c1:
    st.metric("Model", "YOLOv8")

with c2:
    st.metric("Status", "Online")

with c3:
    st.metric("Campus AI", "Ready")

st.markdown("---")

tab1, tab2 = st.tabs(["🖼 Image Detection", "🎥 Video Detection"])

# IMAGE TAB
with tab1:

    uploaded_image = st.file_uploader(
        "Upload Image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_image:

        st.image(uploaded_image, caption="Uploaded Image")

        extension = os.path.splitext(
            uploaded_image.name
        )[1]

        temp_path = os.path.join(
            tempfile.gettempdir(),
            f"upload{extension}"
        )

        with open(temp_path, "wb") as f:
            f.write(uploaded_image.getbuffer())

        with st.spinner("Running AI Detection..."):

            result_path = detect_image(temp_path)

        st.success("Detection Completed")

        st.image(
            result_path,
            caption="Detected Objects",
            use_container_width=True
        )

        with open(result_path, "rb") as file:

            st.download_button(
                "⬇ Download Result",
                file,
                file_name="detected_image.jpg"
            )

# VIDEO TAB
with tab2:

    uploaded_video = st.file_uploader(
        "Upload Video",
        type=["mp4"]
    )

    if uploaded_video:

        extension = os.path.splitext(
            uploaded_video.name
        )[1]

        temp_path = os.path.join(
            tempfile.gettempdir(),
            f"upload_video{extension}"
        )

        with open(temp_path, "wb") as f:
            f.write(uploaded_video.getbuffer())

        with st.spinner("Processing Video..."):

            result_path = detect_video(temp_path)

        st.success("Video Detection Completed")

        st.video(result_path)

        with open(result_path, "rb") as file:

            st.download_button(
                "⬇ Download Video",
                file,
                file_name="detected_video.mp4"
            )
# ---------------- EVENT LOG ----------------
st.markdown("---")

st.subheader("🚨 Event Log")

events = get_events()

if events:
    st.dataframe(
        events,
        use_container_width=True
    )
else:
    st.info(
        "No events detected."
    )