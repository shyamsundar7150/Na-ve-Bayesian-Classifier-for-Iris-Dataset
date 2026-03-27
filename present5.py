import streamlit as st
import pandas as pd
import base64

st.set_page_config(page_title="Naive Bayesian Classifier for Iris Dataset", layout="wide")

# ---------- BACKGROUND IMAGE ----------
def set_bg(image_file):

    with open(image_file, "rb") as file:
        encoded = base64.b64encode(file.read()).decode()

    st.markdown(
        f"""
        <style>

        .stApp {{
            background-image: url("data:image/png;base64,{encoded}");
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }}

        h1,h2,h3,h4,h5,h6,p,li {{
            color:white;
        }}

        .slide-box{{
        height:80vh;
        display:flex;
        justify-content:center;
        align-items:center;
        }}

        .slide-content{{
        text-align:left;
        font-size:28px;
        margin-top:-110px;
        }}

        .slide-title{{
        text-align:center;
        font-size:48px;
        font-weight:bold;
        margin-bottom:25px;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )

set_bg("stream3.png")


# ---------- SIDEBAR ----------
st.sidebar.title("Presentation Slides")

st.sidebar.markdown(
"""
### Project Link
[Open Colab Project](https://colab.research.google.com/drive/1IM_-s_FBoiozcCKP7VvYQDwmtxQV7OmF)

📊 **PPT Presentation**  
[Open PPT Presentation](https://onedrive.live.com/personal/7cf96e7fa5ee36e6/_layouts/15/doc.aspx?resid=08b02179-fff2-40d2-8e11-7e158f8c7a0a&cid=7cf96e7fa5ee36e6)

"""
)

slide = st.sidebar.radio(
    "Go to",
    [
        "Title",
        "Aim",
        "Purpose",
        "Decision Tree Concept",
        "Working Principle",
        "Applications",
        "Advantages"
    ]
)


# -------- TITLE SLIDE --------
if slide == "Title":

    st.markdown("""
    <div style="
    height:80vh;
    display:flex;
    flex-direction:column;
    justify-content:center;
    align-items:center;
    text-align:center;
    color:white;
    font-family:'Patrick Hand', cursive;
    ">

    <p style="font-size:45px;">	 
    Naive Bayesian Classifier for Iris Dataset <br>

    <h2>Machine Learning Algorithm Lab</h2>
	
    <h3>MSc DS & AI</h3>​ 
    
    <h3>Shyam Sundar V</h3> 

    <h3>Reg No: 253692301025</h3> 

    </p>

    </div>
    """, unsafe_allow_html=True)


# -------- AIM --------
elif slide == "Aim":

    st.markdown("""
    <div class="slide-box">
    <div class="slide-content">

    <div class="slide-title">Aim</div>

    • To implement the Naive Bayesian classification algorithm <br>
    • To apply the classifier on the Iris dataset <br>
    • To classify different species of Iris flowers <br>
    • To evaluate the prediction accuracy using test data samples

    </div>
    </div>
    """, unsafe_allow_html=True)


# -------- PURPOSE --------
elif slide == "Purpose":

    st.markdown("""
    <div class="slide-box">
    <div class="slide-content">

    <div class="slide-title">Purpose</div>

    • To understand probabilistic classification techniques in machine learning <br>
    • To explore how Bayes theorem is applied for classification problems <br>
    • To analyze how feature probabilities influence class prediction

    </div>
    </div>
    """, unsafe_allow_html=True)


# -------- CONCEPT --------
elif slide == "Decision Tree Concept":

    st.markdown("""
    <div class="slide-box">
    <div class="slide-content">

    <div class="slide-title">Naive Bayes Concept</div>

    • Naive Bayes is a probabilistic machine learning classifier <br>
    • It is based on Bayes Theorem with an assumption of feature independence <br>
    • It calculates the probability of each class given the input features <br>
    • The class with the highest probability is selected as the prediction

    </div>
    </div>
    """, unsafe_allow_html=True)


# -------- WORKING PRINCIPLE --------
elif slide == "Working Principle":

    st.markdown("""
    <div class="slide-box">
    <div class="slide-content">

    <div class="slide-title">Working Principle</div>

    • The Iris dataset is divided into training and testing data <br>
    • The Naive Bayes model learns probability distributions from training data <br>
    • It calculates posterior probabilities for each class <br>
    • The model predicts the class with the highest probability

    </div>
    </div>
    """, unsafe_allow_html=True)



# -------- APPLICATIONS --------
elif slide == "Applications":

    st.markdown("""
    <div class="slide-box">
    <div class="slide-content">

    <div class="slide-title">Applications</div>

    • Email spam detection systems <br>
    • Text classification and sentiment analysis <br>
    • Medical diagnosis prediction <br>
    • Document categorization and recommendation systems

    </div>
    </div>
    """, unsafe_allow_html=True)


# -------- ADVANTAGES --------
elif slide == "Advantages":

    st.markdown("""
    <div class="slide-box">
    <div class="slide-content">

    <div class="slide-title">Advantages</div>

    • Simple and fast classification algorithm <br>
    • Works well with small training datasets <br>
    • Efficient for high dimensional data <br>
    • Performs well for text and probabilistic classification problems

    </div>
    </div>
    """, unsafe_allow_html=True)