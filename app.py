import pandas as pd
import folium
import streamlit as st
from streamlit_folium import st_folium
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

#load data
df = pd.read_csv('cohorts.csv')

#load model
@st.cache_resource
def load_model():
    return SentenceTransformer('all-MiniLM-L6-v2')

model = load_model()

#encode cohorts
@st.cache_data
def encode_cohorts(texts):
    return model.encode (texts)

cohort_texts = df['combined_text'].tolist()
cohort_embeddings = encode_cohorts(cohort_texts)

#colours
colours = {
    'GLAD study (Genetic links to Anxiety and Depression)': 'blue',
    'DATAMIND':                                             'purple',
    'CRIS (linked to DATAMIND)':                           'darkblue',
    'Our Future Health':                                   'green',
    'Early Psychosis Cohort':                              'orange',
    'Mood disorders':                                      'red',
}

#page
st.title("DIGIT — UK Mental Health Cohort Explorer")
st.write("Search UK mental health cohorts and databases by keyword")

query = st.text_input("Search", placeholder="e.g. depression genomics london")

#search logic

if query:

    query_embedding = model.encode([query])

    similarities = cosine_similarity(query_embedding, cohort_embeddings)[0]

    df['similarity'] = similarities

    threshold = 0.3
    filtered_df = df[df['similarity'] >= threshold].copy()

    filtered_df = filtered_df.sort_values('similarity', ascending=False)

else:
    filtered_df = df.copy()
    filtered_df['similarity'] = None

#result count
st.write(f"Showing {len(filtered_df)} cohort(s)")

#build map
m = folium.Map(location=[54.5, -3.5], zoom_start=6)


for index, row in filtered_df.iterrows():
    colour = colours.get(row['cohort_name'], 'gray')

    if query and row['similarity'] is not None:
        score_text = f"<p><b>Match score:</b> {row['similarity']:.0%}</p>"
    else:
        score_text = ""

    popup_text = f"""
    <div style="font-family: Arial; width: 280px;">
        <h4 style="color: #1F4E79; margin-bottom: 5px;">{row['cohort_name']}</h4>
        <hr style="margin: 4px 0;">
        <p><b>Institution:</b> {row['institution']}</p>
        <p><b>Conditions:</b> {row['conditions']}</p>
        <p><b>Data Types:</b> {row['data_types']}</p>
        <p><b>Sample Size:</b> {row['sample_size']}</p>
        <p><b>Status:</b> {row['dataset_status']}</p>
    </div>
    """

    folium.Marker(
        location=[row['latitude'], row['longitude']],
        popup=folium.Popup(popup_text, max_width=300),
        tooltip=row['cohort_name'],
        icon=folium.Icon(color=colour, icon='info-sign')
    ).add_to(m)


st_folium(m, width=700, height=500)

#results table

if query and len(filtered_df) > 0:
    st.subheader("Top matches")
    display_cols = ['cohort_name', 'conditions', 'data_types', 'similarity']
    display_df = filtered_df[display_cols].copy()
    display_df['similarity'] = display_df['similarity'].apply(lambda x: f"{x:.0%}")
    display_df.columns = ['Cohort', 'Conditions', 'Data Types', 'Match Score']
    st.dataframe(display_df, use_container_width=True)