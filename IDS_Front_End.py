import streamlit as st
import joblib as jb
loaded_model = jb.load('C:\\Users\\Lenovo\\Desktop\\AI Project Loan Approval System\\loan_pred.joblib')
predictions = 0

options = {0: "No", 1: "Yes"}
def Loan():
    Loan_amount = st.number_input("Enter Loan Amount:", min_value=0.0)
    return Loan_amount
def interestRate():
    interest = st.number_input("Enter Interest Rate:", min_value=0.0)
    return interest
def term():
    termValue = st.number_input("Enter Term Value:", min_value=0.0)
    return termValue
def propertyValue():
    property = st.number_input("Enter property Value:", min_value=0.0)
    return property
def incomeValue():
    income = st.number_input("Enter Income Value:", min_value=0.0)
    return income
def creditScore():
    credit = st.number_input("Enter Credit Score:", min_value=0.0)
    return credit
def DTIR():
    Dtir_value = st.number_input("Enter Debt To Income Ration:", min_value=0.0)
    return Dtir_value
def LoanType2():
    type2 = st.selectbox("Are You From Loan Type 2?", options=list(options.keys()), format_func=lambda option: options[option])
    return type2
def LoanType3():
    type3 = st.selectbox("Are You From Loan Type 3?", options=list(options.keys()), format_func=lambda option: options[option])
    return type3
def age35_44():
    age = st.selectbox("Are You From Age 35-44?", options=list(options.keys()), format_func=lambda option: options[option])
    return age
def age45_54():
    age = st.selectbox("Are You From Age 45-54?", options=list(options.keys()), format_func=lambda option: options[option])
    return age
def age55_64():
    age = st.selectbox("Are You From Age 55-64?", options=list(options.keys()), format_func=lambda option: options[option])
    return age
def age65_74():
    age = st.selectbox("Are You From Age 65-74?", options=list(options.keys()), format_func=lambda option: options[option])
    return age
def age_25():
    age = st.selectbox("Is Your Age Is Less Than 25?", options=list(options.keys()), format_func=lambda option: options[option])
    return age
def age_greate_74():
    age = st.selectbox("Is Your Age Is Greater Than 74?", options=list(options.keys()), format_func=lambda option: options[option])
    return age

def main():
    st.title("Loan Approvement System")

    step = st.session_state.get('step', 1)
    progress_bar = st.progress(step / 15)
    disable_button = (step >= 16)
    
    l, i, t, p, income, cs, d, lt2, lt3, a35, a45, a55, a65, a25, a74 = 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
    with st.form(key='multi_step_form'):
        
        if step == 1:
            l = Loan()
        elif step == 2:
            i = interestRate()
        elif step == 3:
            t = term()
        elif step == 4:
            p = propertyValue()
        elif step == 5:
            income = incomeValue()
        elif step == 6:
            cs = creditScore()
        elif step == 7:
            d = DTIR()
        elif step == 8:
            lt2 = LoanType2()
        elif step == 9:
            lt3 = LoanType3()
        elif step == 10:
            a35 = age35_44()
        elif step == 11:
            a45 = age45_54()
        elif step == 12:
            a55 = age55_64()
        elif step == 13:
            a65 = age65_74()
        elif step == 14:
            a25 = age_25()
        elif step == 15:
            a74 = age_greate_74()
            predictions = loaded_model.predict([[l, i, t, p, income, cs, d, lt2, lt3, a35, a45, a55, a65, a25, a74]])[0]
            st.title("Prediction")
            if predictions == 1:
                st.write("Hurray! Your Application For Loan Will Approve!!!")
            else:
                st.write("oh! Your Application For Loan will not Approve!!!")
            st.title("Summary")
            st.write(f"Loan Amount: {l}")
            st.write(f"Interest Rate: {i}")
            st.write(f"Term: {t}")
            st.write(f"Property Value: {p}")
            st.write(f"Income: {income}")
            st.write(f"Credit Score: {cs}")
            st.write(f"Debt to Income Ratio: {d}")
            st.write(f"Loan Type 2: {lt2}")
            st.write(f"Loan Amount: {lt3}")
            st.write(f"Age between 35-44: {a35}")
            st.write(f"Age between 45-54 : {a45}")
            st.write(f"Age between 54-65: {a55}")
            st.write(f"Age between 65-74: {a65}")
            st.write(f"Age under 25: {a25}")
            st.write(f"Age greater than 74: {a74}")
        if st.form_submit_button('Next Step') and step < 15:
            progress_bar.progress(step / 15)
            st.session_state.step = step + 1
    if st.button('Restart'):
        st.session_state.step = 1
if __name__ == '__main__':
    main()
