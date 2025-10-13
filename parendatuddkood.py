import streamlit as st

st.set_page_config(
    page_title="Sünnipäevakingitus isale, 11/10/2025",
    page_icon="🍷",
    layout="centered",
)

st.title("Sünnipäevakingitus isale, 11/10/2025")
st.subheader("Tere, Ago! 🍷")
st.write("Veinide ostu-müügi kalkulaator")

ostutüüp = st.selectbox("Vali ostutüüp:", ["Mitu üksikut ostu", "Hulgiost"])

if ostutüüp == "Mitu üksikut ostu":
    st.write("### Sisesta ostud (0 lõpetamiseks)")
    ostuhinnad = []
    while True:
        ost = st.number_input(f"Ost {len(ostuhinnad)+1} (€):", min_value=0.0, step=0.01, key=f"ost{len(ostuhinnad)}")
        if ost == 0:
            break
        ostuhinnad.append(ost)
    
    st.write("### Sisesta müügihinnad (0 lõpetamiseks)")
    muugihinnad = []
    while True:
        muuk = st.number_input(f"Müük {len(muugihinnad)+1} (€):", min_value=0.0, step=0.01, key=f"muuk{len(muugihinnad)}")
        if muuk == 0:
            break
        muugihinnad.append(muuk)

    transport = st.number_input("Transpordikulud kokku (€):", min_value=0.0, step=0.01)
    maksud = st.number_input("Maksud kokku (€):", min_value=0.0, step=0.01)

    if st.button("Arvuta kasum"):
        if len(ostuhinnad) == 0 or len(muugihinnad) == 0 or len(ostuhinnad) != len(muugihinnad):
            st.error("Veendu, et oled sisestanud ostud ja müügid ning nende arv ühtib!")
        else:
            aritmOst = sum(ostuhinnad)/len(ostuhinnad)
            aritmMuuk = sum(muugihinnad)/len(muugihinnad)
            kulud_kokku = sum(ostuhinnad) + transport + maksud
            tulu_kokku = sum(muugihinnad)
            kasum_kokku = tulu_kokku - kulud_kokku
            tulu_pudeli_kohta = kasum_kokku / len(ostuhinnad)

            st.markdown("### Kokkuvõte")
            st.write(f"Keskmine ostuhind: {aritmOst:.2f} €")
            st.write(f"Keskmine müügihind: {aritmMuuk:.2f} €")
            st.write(f"Summaarsed maksud: {maksud:.2f} €")
            st.write(f"Kulud kokku (ost + transport + maksud): {kulud_kokku:.2f} €")
            st.write(f"Tulu kokku (müük): {tulu_kokku:.2f} €")
            st.write(f"Kasum kokku: {kasum_kokku:.2f} €")
            st.write(f"Tulu pudeli kohta keskmiselt: {tulu_pudeli_kohta:.2f} €")

else:  # Hulgiost
    st.write("### Hulgiost")
    kogus = st.number_input("Pudelite kogus:", min_value=1, step=1)
    ost = st.number_input("Ostuhind ühe pudeli kohta (€):", min_value=0.0, step=0.01)
    transport = st.number_input("Transpordikulud kokku (€):", min_value=0.0, step=0.01)
    muuk = st.number_input("Müügihind ühe pudeli kohta (€):", min_value=0.0, step=0.01)
    maksud = st.number_input("Maksud kokku (€):", min_value=0.0, step=0.01)

    if st.button("Arvuta kasum"):
        kulud_kokku = ost*kogus + transport + maksud
        tulu_kokku = muuk*kogus
        kasum_kokku = tulu_kokku - kulud_kokku
        tulu_pudeli_kohta = kasum_kokku / kogus

        st.markdown("### Kokkuvõte")
        st.write(f"Ostuhind ühe pudeli kohta: {ost:.2f} €")
        st.write(f"Müügihind ühe pudeli kohta: {muuk:.2f} €")
        st.write(f"Summaarsed maksud: {maksud:.2f} €")
        st.write(f"Kulud kokku (ost + transport + maksud): {kulud_kokku:.2f} €")
        st.write(f"Tulu kokku (müük): {tulu_kokku:.2f} €")
        st.write(f"Kasum kokku: {kasum_kokku:.2f} €")
        st.write(f"Tulu pudeli kohta keskmiselt: {tulu_pudeli_kohta:.2f} €")
