import streamlit as st


st.sidebar.title("NewCar future")

carros = ["Dodge Ram", "Nissan Kicks", "Honda City"]
carro = st.sidebar.selectbox("escolha o seu carro:", carros)


st.title("NewCar future")
st.image(f"{carro}.png")
st.write(f"Você alugou esse {carro}")

dias = st.text_input(f"Quantos dias você alugou o {carro}?")
km = st.text_input(f"Quantos km você rodou com o {carro}?")

if carro == "Dodge Ram":
    diaria = 2.500

elif carro == "Nissan Kicks":
    diaria = 450


elif carro == "Honda City":
    diaria = 280


if st.button("calcular"):
    dias = int(dias)
    km = int(km)

    total = (dias * diaria) + (km * 0.15)

    st.warning(f"O total a se pagar é de R${total}.")

