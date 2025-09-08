import streamlit as st
import os
from PIL import Image
import json

st.set_page_config(layout='wide')

root_path = "prog_content_testset_sampled"
all_cats = [i for i in os.listdir(root_path) if not i.startswith('.') and os.path.isdir(f'{root_path}/{i}')]
all_cats = [None] + all_cats
selected_cat = st.selectbox("Select category", all_cats)

if selected_cat:
    # st.write(os.listdir(f'{root_path}/{selected_cat}'))
    all_folders = [i for i in os.listdir(f'{root_path}/{selected_cat}') if not i.startswith('.') and os.path.exists(f'{root_path}/{selected_cat}/{i}/garment_cropped_upscaled.jpg') and os.path.exists(f'{root_path}/{selected_cat}/{i}/reference_upscaled.jpg') and os.path.exists(f'{root_path}/{selected_cat}/{i}/tryon_comfy.png')]
    st.markdown(f"**Found {len(all_folders)} examples in category {selected_cat}**")
    for ind_folder in all_folders:
        garment_img = Image.open(f'{root_path}/{selected_cat}/{ind_folder}/garment_cropped_upscaled.jpg')
        # cropped_garment_img = Image.open(f'{root_path}/{selected_cat}/{ind_folder}/cropped_garment.jpg')
        pin_ref_img = Image.open(f'{root_path}/{selected_cat}/{ind_folder}/garment_cropped_upscaled.jpg')
        # masked_pin_ref_img = Image.open(f'{root_path}/{selected_cat}/{ind_folder}/reference_altered.jpg')
        gen_img = Image.open(f'{root_path}/{selected_cat}/{ind_folder}/tryon_comfy.png')
        # wan_output = Image.open(f'{root_path}/{selected_cat}/{ind_folder}/wan_multi_ref.png')
        # with open(f'{root_path}/{selected_cat}/{ind_folder}/metadata.json', 'r') as f:
        #     meta = json.load(f)

        # st.markdown(f"**{ind_folder} - {meta['category']}**")
        st.markdown(f'**{ind_folder}**')
        # st.markdown(f"**Prompt: {meta['image_generation_prompt']}**")
        cols = st.columns(6)
        cols[0].write('garment image')
        cols[0].image(garment_img)
        cols[1].write('pin reference image')
        cols[1].image(pin_ref_img)
        cols[2].write('Comfy Tryon image')
        cols[2].image(gen_img)

        st.divider()
# all_folders = [i for i in os.listdir(root_path) if not i.startswith('.') and os.path.exists(f'{root_path}/{i}/garment.jpg') and os.path.exists(f'{root_path}/{i}/reference.jpg') and os.path.exists(f'{root_path}/{i}/generated_image.jpg') and os.path.exists(f'{root_path}/{i}/meta.json')]