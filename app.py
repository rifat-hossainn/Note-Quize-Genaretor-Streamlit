import streamlit as st
from api_calling import notegenarator, quizegenarator
from PIL import Image


st.title("Note Summary and Quize Generator")

st.markdown("Upload up to 3 image to zenarate quize and get note")

st.divider()

with st.sidebar:
    st.header("Controler")



#image upload 



    images=st.file_uploader(
        "Upload images here",
        type=["jpg","png","jpeg"],
        accept_multiple_files=True
    )

    if images:
        if len(images)>3:
            st.error("Upload At max 3 images")

        else:
            col=st.columns(len(images))

            for i, img in enumerate(images):
                with col[i]:
                    st.image(images)




    selestbox=st.selectbox(
        "select an option",
        ("Easy","Medium","Hard"),
        index=None
    )
   

    pressed=st.button("click button to initiate AI", type="primary")


if pressed:
    if not images:
        st.error("Please Upload at lest 1 images")

    if not selestbox:
        st.error("Please select lebel")

    else:



        with st.container(border=True):
            st.subheader("Your note")
            
            pil_image=[]

            for img in images:
                pil_image.append(Image.open(img))

            note=notegenarator(pil_image)
            st.text(note)
        
        st.divider()

        with st.container(border=True):
            st.subheader("Your Quize")
            quize=quizegenarator(pil_image,selestbox)
            st.text(quize)
        
        st.divider()