import pandas as pd
import numpy as np
import pickle as pk
import streamlit as st

# Model ve veri yükleme
model = pk.load(open('eniyi.pkl', 'rb'))
cars_data = pd.read_csv('Veri.csv')

# Araba markasını alma fonksiyonu
def get_brand_name(car_name):
    car_name = car_name.split(' ')[0]
    return car_name.strip()
cars_data['name'] = cars_data['name'].apply(get_brand_name)

# Streamlit arayüzü
st.title('Araba Fiyat Tahmini')
st.write("Bu uygulama, çeşitli özelliklere göre bir arabanın fiyatını tahmin etmek için bir makine öğrenimi modeli kullanır.")

# Kenar çubuğu
with st.sidebar:
    st.image('SoheybCar.jpg')  # Araba resmi ekleyin
    st.header('Araba Bilgileri')
    name = st.selectbox('Marka Seçin', cars_data['name'].unique())
    fuel = st.selectbox('Yakıt Türü', cars_data['fuel'].unique())
    seller_type = st.selectbox('Satıcı Türü', cars_data['seller_type'].unique())
    transmission = st.selectbox('Vites Türü', cars_data['transmission'].unique())
    owner = st.selectbox('Sahiplik', cars_data['owner'].unique())

# Ana alan
col1, col2 = st.columns(2)
with col1:
    year = st.slider('Üretim Yılı', 1994, 2024)
    km_driven = st.slider('Kilometre', 11, 200000)
    mileage = st.slider('Yakıt Tüketimi (km/l)', 10, 40)

with col2:
    engine = st.slider('Motor Hacmi (cc)', 700, 5000)
    max_power = st.slider('Maksimum Güç (hp)', 0, 200)
    seats = st.slider('Koltuk Sayısı', 5, 10)

# Tahmin butonu
if st.button("Tahmin Et"):
    # Veri ön işleme
    input_data_model = pd.DataFrame(
        [[name, year, km_driven, fuel, seller_type, transmission, owner, mileage, engine, max_power, seats]],
        columns=['name', 'year', 'km_driven', 'fuel', 'seller_type', 'transmission', 'owner', 'mileage', 'engine', 'max_power', 'seats'])

    input_data_model['owner'].replace(['First Owner', 'Second Owner', 'Third Owner',
                                    'Fourth & Above Owner', 'Test Drive Car'], [1, 2, 3, 4, 5], inplace=True)
    input_data_model['fuel'].replace(['Diesel', 'Petrol', 'LPG', 'CNG'], [1, 2, 3, 4], inplace=True)
    input_data_model['seller_type'].replace(['Individual', 'Dealer', 'Trustmark Dealer'], [1, 2, 3], inplace=True)
    input_data_model['transmission'].replace(['Manual', 'Automatic'], [1, 2], inplace=True)
    input_data_model['name'].replace(['Maruti', 'Skoda', 'Honda', 'Hyundai', 'Toyota', 'Ford', 'Renault',
                                    'Mahindra', 'Tata', 'Chevrolet', 'Datsun', 'Jeep', 'Mercedes-Benz',
                                    'Mitsubishi', 'Audi', 'Volkswagen', 'BMW', 'Nissan', 'Lexus',
                                    'Jaguar', 'Land', 'MG', 'Volvo', 'Daewoo', 'Kia', 'Fiat', 'Force',
                                    'Ambassador', 'Ashok', 'Isuzu', 'Opel'],
                                    [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31]
                                    , inplace=True)

    # Tahmin
    with st.spinner('Tahmin ediliyor...'):  # İlerleme göstergesi
        car_price = model.predict(input_data_model)

    # Sonuçları gösterme
    st.markdown(f"<h2 style='color:white;'>Tahmini Fiyat: {int(car_price[0])} Da (Cezayir Dinarı) </h2>", unsafe_allow_html=True)
