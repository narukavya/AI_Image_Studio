import streamlit as st
from dotenv import load_dotenv
import os
from PIL import Image

from src.image_generator import ImageGenerator
from src.prompt_templates import styles
from src.utils import save_image
from src.gallery import get_images
from src.history import save_history, get_history
from src.gallery import (get_images,delete_image)
from src.stats import get_stats

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="AI Image Studio",
    page_icon="🎨",
    layout="wide"
)

# Title
st.title("🎨 AI Image Studio")
st.write("Generate AI-powered images using Stability AI")

# Tabs
tab1, tab2, tab3, tab4 = st.tabs(
    ["Generator", "Gallery", "History", "Dashboard"]
)


# API Key
api_key = os.getenv("STABILITY_API_KEY")

# Generator Object
generator = ImageGenerator(api_key)

# Sidebar
st.sidebar.header("Generation Settings")

style = st.sidebar.selectbox(
    "Select Style",
    list(styles.keys())
)

negative_prompt = st.sidebar.text_area(
    "Negative Prompt",
    placeholder="blurry, low quality, distorted face, extra fingers"
)


with tab1:

    prompt = st.text_area(
        "Enter Prompt",
        height=150,
        placeholder="Example: A futuristic smart city with flying cars..."
    )

    if st.button("Generate Image"):

        if prompt.strip():

            final_prompt = (
                styles[style] + " " + prompt
            )

            with st.spinner("Generating image..."):

                try:

                    image_bytes = generator.generate(
                        final_prompt,
                        negative_prompt
                    )

                    filepath = save_image(
                        image_bytes
                    )

                    save_history(
                        prompt,
                        style,
                        negative_prompt
                    )

                    st.success(
                        f"Image saved: {filepath}"
                    )

                    st.image(
                        image_bytes,
                        caption="Generated Image",
                        use_container_width=True
                    )

                    st.download_button(
                        label="Download Image",
                        data=image_bytes,
                        file_name="generated_image.png",
                        mime="image/png"
                    )

                except Exception as e:

                    st.error(
                        f"Error: {str(e)}"
                    )

        else:

            st.warning(
                "Please enter a prompt."
            )


with tab2:

    st.subheader("🖼 Generated Image Gallery")

    images = get_images()

    if not images:

        st.info(
            "No images generated yet."
        )

    else:

        st.success(
            f"Total Images: {len(images)}"
        )

        cols = st.columns(3)

        for idx, image_path in enumerate(images):

            with cols[idx % 3]:

                try:

                    img = Image.open(
                        image_path
                    )

                    st.image(
                        img,
                        use_container_width=True
                    )

                    st.caption(
                        os.path.basename(image_path)
                    )

                    if st.button(
                        "🗑 Delete",
                        key=image_path
                    ):

                        delete_image(image_path)

                        st.rerun()

                except Exception as e:

                    st.error(
                        f"Could not load image: {image_path}"
                    )

with tab3:

    st.subheader(
        "📜 Prompt History"
    )

    history = get_history()

    if not history:

        st.info(
            "No history available."
        )

    else:

        for item in reversed(history):

            with st.expander(
                item["timestamp"]
            ):

                st.write(
                    f"**Prompt:** {item['prompt']}"
                )

                st.write(
                    f"**Style:** {item['style']}"
                )

                st.write(
                    f"**Negative Prompt:** {item['negative_prompt']}"
                )

with tab4:

    st.subheader(
        "📊 Dashboard"
    )

    stats = get_stats()

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Total Images",
            stats["total_images"]
        )

    with col2:

        st.metric(
            "Storage Used (MB)",
            stats["total_size_mb"]
        )