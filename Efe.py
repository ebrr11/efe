import streamlit as st
import random

st.set_page_config(page_title="💖", page_icon="🧸", layout="centered")

# ---------------- STATE ----------------
if "no" not in st.session_state:
    st.session_state.no = 0

if "yes" not in st.session_state:
    st.session_state.yes = False

name = "Efe"  # burayı değiştir


# ---------------- CSS ----------------
st.markdown("""
<style>

html, body, [data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg,#ffe6f2,#ffd6ec,#ffcce6);
    font-family: "Comic Sans MS", cursive;
}

/* Ortadaki kart */
.card {
    max-width: 520px;
    margin: auto;
    padding: 40px;
    border-radius: 30px;
    background: white;
    box-shadow: 0 10px 40px rgba(255,105,180,0.25);
    text-align: center;
}

/* Butonlar */
.stButton>button {
    border-radius: 25px;
    height: 60px;
    width: 100%;
    font-weight: bold;
    transition: 0.25s;
}

.stButton>button:hover {
    transform: scale(1.1);
}

</style>
""", unsafe_allow_html=True)


# ---------------- FUNCTIONS ----------------
def yes_click():
    st.session_state.yes = True
    st.balloons()

def no_click():
    st.session_state.no += 1


# ---------------- UI ----------------
st.markdown('<div class="card">', unsafe_allow_html=True)

if st.session_state.yes:

    # KUTLAMA AYICIK
    st.image("https://media.tenor.com/gUiu1zyxfzYAAAAi/bear-kiss-bear-kisses.gif")

    st.markdown(
        f"<h1 style='color:#ff4da6;'>Yaaaay {name} 💖🧸</h1>",
        unsafe_allow_html=True
    )
    st.write("Artık sevgiliyiz 😍💘")

else:

    # NORMAL AYICIK
    st.image("https://gifdb.com/images/high/cute-love-bear-roses-ou7zho5oosxnpo6k.gif")

    st.markdown(
        f"<h2 style='color:#ff69b4;'> {name}, sevgilim olur musun? 💌 </h2>",
        unsafe_allow_html=True
    )

    yes_size = 18 + st.session_state.no * 7

    # NO kaçma efekti
    no_pos = random.randint(0, 2)
    cols = st.columns(3)

    # YES hep ortada
    with cols[1]:
        st.markdown(
            f"""
            <style>
            div[data-testid="column"]:nth-of-type(2) button {{
                font-size:{yes_size}px !important;
                background:#ff69b4 !important;
                color:white !important;
            }}
            </style>
            """,
            unsafe_allow_html=True
        )
        st.button("YES 💖", on_click=yes_click)

    # NO rastgele
    with cols[no_pos]:
        st.markdown(
            """
            <style>
            button[kind="secondary"] {
                background:#ffc1e3 !important;
                color:white !important;
            }
            </style>
            """,
            unsafe_allow_html=True
        )
        st.button("No 🙈", on_click=no_click)

st.markdown('</div>', unsafe_allow_html=True)
