import streamlit as st
import pickle
from PIL import Image

# Define a mapping dictionary for label encoding
label_mapping = {'Male': 1, 'Female': 0}

def main():
    st.title(":rainbow[LIVER FAILURE PREDICTION]")
    image = Image.open('download.jpeg')
    st.image(image, width=700)

    Age = st.text_input(':green[Age]', "type_here")
    gender = st.radio("sex", ['Male', 'Female'])

    # Map gender to numerical value
    sex = label_mapping[gender]

    TB = st.text_input(':green[TB]', "type_here")
    DB = st.text_input(':red[DB]', "type_here")
    Alkphos = st.text_input(':yellow[Alkphos]', "type_here")
    Sgpt = st.text_input(':brown[Sgpt]', "type_here")
    Sgot = st.text_input(':blue[Sgot]', "type_here")
    TP = st.text_input(':green[TP]', "type_here")
    ALB = st.text_input(':orange[ALB]', "type_here")
    AG_Ratio = st.text_input(':orange[AG_Ratio]', "type_here")

    # Check if all inputs are filled
    if Age != "type_here" and TB != "type_here" and DB != "type_here" and Alkphos != "type_here" \
            and Sgpt != "type_here" and Sgot != "type_here" and TP != "type_here" and ALB != "type_here" \
            and AG_Ratio != "type_here":
        try:
            features = [float(Age), sex, float(TB), float(DB), float(Alkphos), float(Sgpt), float(Sgot),
                        float(TP), float(ALB), float(AG_Ratio)]
            model = pickle.load(open('model.sav', 'rb'))
            scaler = pickle.load(open('scaler.sav', 'rb'))
            pred = st.button('Predict')

            if pred:
                predictions = model.predict(scaler.transform([features]))

                if predictions == 1:
                    st.write('NOT SUFFERING LIVER DISEASE')
                else:
                    st.write(' SUFFERING OF LIVER DISEASE')

        except ValueError:
            st.error("Please input valid numerical values.")

if __name__ == "__main__":
  main()
