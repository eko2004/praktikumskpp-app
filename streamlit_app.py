import streamlit as st

st.title('Aplikasi kalkulator sederhana dengan Streamlit')

# Fitur Kalkulator sederhana
def kalkulator(operand1, operand2, operator):
    if operator == '+':
        return operand1 + operand2
    elif operator == '-':
        return operand1 - operand2
    elif operator == '*':
        return operand1 * operand2
    elif operator == '/':
        if operand2 != 0:
            return operand1 / operand2
        else:
            return 'Pembagi tidak boleh nol'
    else:
        return 'Operator tidak valid'

st.header('Kalkulator Sederhana')
operand1 = st.number_input('Masukkan operand 1', value=0.0)
operand2 = st.number_input('Masukkan operand 2', value=0.0)
operator = st.selectbox('Pilih operator', ['+', '-', '*', '/'])
if st.button('Hitung'):
    hasil = kalkulator(operand1, operand2, operator)
    st.write('Hasil:', hasil)

# Fitur Konversi suhu
def konversi_suhu(nilai, satuan_awal, satuan_tujuan):
    if satuan_awal == 'Celcius':
        c = nilai
    elif satuan_awal == 'Reamur':
        c = nilai * 5/4
    elif satuan_awal == 'Fahrenheit':
        c = (nilai - 32) * 5/9
    else:
        return 'Satuan awal tidak valid'

    if satuan_tujuan == 'Celcius':
        return c
    elif satuan_tujuan == 'Reamur':
        return c * 4/5
    elif satuan_tujuan == 'Fahrenheit':
        return c * 9/5 + 32
    else:
        return 'Satuan tujuan tidak valid'

st.header('Konversi Suhu')
nilai = st.number_input('Masukkan nilai suhu', value=0.0)
satuan_awal = st.selectbox('Pilih satuan awal', ['Celcius', 'Reamur', 'Fahrenheit'])
satuan_tujuan = st.selectbox('Pilih satuan tujuan', ['Celcius', 'Reamur', 'Fahrenheit'])
if st.button('Konversi suhu'):
    hasil_konversi = konversi_suhu(nilai, satuan_awal, satuan_tujuan)
    st.write(f'Hasil konversi: {hasil_konversi} {satuan_tujuan}')

# Fitur Deret Fibonacci
def fibonacci(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    fib = [0, 1]
    while len(fib) < n:
        fib.append(fib[-1] + fib[-2])
    return fib

st.header('Deret Fibonacci')
n = st.number_input('Masukkan jumlah deret Fibonacci yang diinginkan (n)', min_value=0, step=1, value=0)
if st.button('Hasilkan deret Fibonacci'):
    hasil_fib = fibonacci(n)
    st.write(f'Deret Fibonacci hingga {n} nilai: {hasil_fib}')
