import streamlit as st

# ❤️ Red CSS Style
red_style = """
<style>
/* Page background */
.main {
    background-color: #ffe8e8 !important;
}

/* Title color */
h1 {
    color: #b30000 !important;
    font-weight: 900;
}

/* Team card */
.team-card {
    background-color: #ffd6d6;
    border-radius: 15px;
    padding: 18px;
    margin-bottom: 25px;
    box-shadow: 0px 4px 10px rgba(255, 0, 0, 0.25);
    border-left: 5px solid #ff1a1a;
}

/* Name */
.team-name {
    font-size: 22px;
    font-weight: 800;
    color: #990000;
}

/* Role */
.team-role {
    font-size: 16px;
    color: #7a0000;
    font-weight: 600;
}
</style>
"""

st.markdown(red_style, unsafe_allow_html=True)

def run():
    st.title("❤️ Meet Our Team 🔥")

    members = [
        ("MUHAMMAD ATHALLAH ANARGYA (004202400014)", "Make Coding and Streamlit Application", "assets/athallah.png"),
        ("AL RAZI RAYHAN DHANI (004292400110)", "Making Report", "assets/alrazi.png"),
    ]

    for name, role, photo in members:
        st.markdown("<div class='team-card'>", unsafe_allow_html=True)

        col1, col2 = st.columns([1, 2])

        with col1:
            st.image(photo, width=160)

        with col2:
            st.markdown(f"<div class='team-name'>🔥 {name}</div>", unsafe_allow_html=True)
            st.markdown(f"<div class='team-role'>📌 {role}</div>", unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)
