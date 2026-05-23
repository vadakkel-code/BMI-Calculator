import streamlit as st
#setting app title and layout
st.set_page_config(page_title="BMI Calculator")
st.title("BMI CALCULATOR")
st.write("enter details below to calculate BMI")
#two columns for user input
col1,col2=st.columns(2)
weight =st.number_input("Weight (kg)")
height =st.number_input("Height (cm)")
#calculate bmi
if height>0:
    height_m=height/100 #cm to meter
    bmi=weight/(height_m**2)
    st.divider()
    st.header(f"BMI:{bmi:.2f}")
#setting category and color
    if bmi<18.5:
        category="underweight"
        color="blue"
    elif 18.5<=bmi<25:
        category="Normal weight"
        color="green"
    elif 25<=bmi<30:
        category="/overweight"
        color="orange"
    else:
        category="Obese"
        color="red"
    st.subheader(f"Category:{color}[{category}]")
    #setting progress bar for visual representation
    progress_val = min(bmi / 40, 1.0)
    st.progress(progress_val)
else:
    st.error("Height must be greater than zero.")

