import streamlit as st
from few_shot import FewShotPosts
from post_generator import generate_post
from PIL import Image
import base64

def get_base64_image(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()


# Load your profile image
profile_img = Image.open("assets/profile.jpg")
profile_img = profile_img.resize((44, 44))

st.set_page_config(page_title="LinkedIn Post Generator", layout="centered")

# Load custom CSS
with open("styles.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

def main():
    st.markdown("<h1>LinkedIn Post Generator</h1>", unsafe_allow_html=True)
    # st.markdown("<div class='subtitle'>Simple, clean, distraction-free.</div>", unsafe_allow_html=True)

    fs = FewShotPosts()
    tags = fs.get_tags()

    length_options = ["Short", "Medium", "Long"]
    language_options = ["English", "Hinglish"]

    col1, col2, col3 = st.columns(3)

    with col1:
        selected_tag = st.selectbox("Topic", tags)

    with col2:
        selected_length = st.selectbox("Length", length_options)

    with col3:
        selected_language = st.selectbox("Language", language_options)

    if st.button("Generate"):
        with st.spinner("Generating..."):
            full_post = generate_post(selected_length, selected_language, selected_tag)

        # See More handling
        short_version = full_post[:220] + "..." if len(full_post) > 220 else full_post
        expanded = st.session_state.get("expanded", False)

        st.markdown("<div class='main'><div class='feed-container'>", unsafe_allow_html=True)

# Banner
        banner_img = get_base64_image("assets/banner.png")
        st.markdown(
            f"""
            <div style="
                width: 100%;
                height: 160px;
                background-image: url('data:image/png;base64,{banner_img}');
                background-size: cover;
                background-position: center;
                border-radius: 8px 8px 0 0;
                margin-bottom: -22px;
            ">
            </div>
            """,
            unsafe_allow_html=True
        )



        # Profile Header (Your REAL Identity)
        colA, colB = st.columns([1, 12])
        with colA:
            st.image(profile_img, width=44)
        with colB:
            st.markdown("""
                <div style="line-height:1.2;">
                    <span style="font-weight:600; font-size:0.95rem; color:#111;">Aaditi Bhale</span><br>
                    <span style="font-size:0.8rem; color:#666;">Data Science Student • Medi-Caps University</span>
                </div>
            """, unsafe_allow_html=True)

        # Post body
        st.markdown("<div class='post-card'>", unsafe_allow_html=True)

        if expanded:
            st.write(full_post)
        else:
            st.write(short_version)

        if len(full_post) > 220:
            if st.button("See more"):
                st.session_state.expanded = True
                st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)

        # Interaction Bar
        st.markdown("""
        <div class='interaction-bar'>
            <span>Like</span>
            <span>Comment</span>
            <span>Repost</span>
            <span>Send</span>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("</div></div>", unsafe_allow_html=True)


        # Clean copy-friendly output
        # st.code(post, language=None)

if __name__ == "__main__":
    main()
