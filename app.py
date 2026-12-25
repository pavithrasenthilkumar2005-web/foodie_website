import streamlit as st

st.set_page_config(
    page_title="FOODIE",
    page_icon="🍕",
    layout="wide",
)

st.markdown("""
<style>

/.*Website background */
.stApp {
background-color:#fff8f0;
}
/* Title Animation */
.food-title {
color: #ff5722;
font-size: 50px;
Text-align: Center;
animation:  float 5s infinite ease-in-out;
} 
/* Floatig Effect */
@Keyframes float {
0% {
transform:
translateY(0px);
}
50% {
transform:
translateY(-112px);
}
100% {
transform:
translateY(0px);
}
}
/*Welcome message Animation */
.welcome{
text-alig: center;
color: #333333;
animation: slide 3s ease;
}
/*slide effect */
@Keyframes slide{
from{
transform:
translateX(-100px);
opacity: 0;
}
to{
transform: translateX(0);
opacity: 1;
}
}
/*Food Image Animation */
div[data-testid="stImage"] imag{
width: 200px;
height: 150px;
object-fit: cover;
border-radius: 15px;
animation: fade 5s ease-in;
transition: transform 0.5s ease;
}
/* Fade Effect */
@keyframes fade {
    from {
        opacity: 0;
    }
    to {
        opacity: 1;
    }
}

/* Image Hover Effect */
div[data-testid="stImage"] img:hover {
    transform: scale(1.1);
}

/* Button Design */
.stButton > button {
    background-color: #ff5722;
    color: white;
    border-radius: 10px;
    border: none;
    transition: 0.4s;
}

/* Button Hover Animation */
.stButton > button:hover {
    background-color: #e64a19;
    transform: scale(1.1);
}

</style>
}

</style>
""", unsafe_allow_html=True)

# Animated Title
st.markdown(
    '<h1 class="food-title">🍕 FOODIE</h1>',
    unsafe_allow_html=True
)

# Animated Welcome Message
st.markdown(
    '<h3 class="welcome">Delicious Food, Delivered Fresh!</h3>',
    unsafe_allow_html=True
)

# Food Categories
st.markdown("## Explore Categories")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.write("🍕 Pizza")

with col2:
    st.write("🍔 Burger")

with col3:
    st.write("🍗 Biriyani")

with col4:
    st.write("🥞 Dosa")

st.markdown("## Popular Food")

food1, food2, food3, food4 = st.columns(4)

with food1:
    st.image("images/biriyani.jpg")
    st.subheader("Chicken Biryani")
    st.write("₹249")
    st.button("order now",key="biriyani")
with food2:
    st.image("images/burger.jpg")
    st.subheader("Chicken Burger")
    st.write("₹149")
    st.button("order now",key="burger")
with food3:
    st.image("images/pizza.jpg")
    st.subheader("Cheese Pizza")
    st.write("₹199")
    st.button("order now",key="pizza")
with food4:
    st.image("images/dosa.jpg")
    st.subheader("Crispy Dosa")
    st.write("₹100")
    st.button("order now",key="dosa")

