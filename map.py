import pandas as pd
import folium


df = pd.read_csv('cohorts.csv')

m = folium.Map(location=[54.5, -3.5], zoom_start=6)

colours = {
    'GLAD study (Genetic links to Anxiety and Depression)': 'blue',
    'DATAMIND':                                             'purple',
    'CRIS (linked to DATAMIND)':                           'darkblue',
    'Our Future Health':                                   'green',
    'Early Psychosis Cohort':                              'orange',
    'Mood disorders':                                      'red',
}

for index, row in df.iterrows():

    colour = colours.get(row['cohort_name'], 'gray')

    popup_text = f"""
    <div style="font-family: Arial; width: 280px;">
        <h4 style="color: #1F4E79; margin-bottom: 5px;">{row['cohort_name']}</h4>
        <hr style="margin: 4px 0;">
        <p><b>Institution:</b> {row['institution']}</p>
        <p><b>Conditions:</b> {row['conditions']}</p>
        <p><b>Data Types:</b> {row['data_types']}</p>
        <p><b>Sample Size:</b> {row['sample_size']}</p>
        <p><b>Status:</b> {row['dataset_status']}</p>
        <p><b>Commercial Partnership:</b> {row['commercial_partnership']}</p>
    </div>
    """

    folium.Marker(
        location=[row['latitude'], row['longitude']],
        popup=folium.Popup(popup_text, max_width=300),
        tooltip=row['cohort_name'],
        icon=folium.Icon(color=colour, icon='info-sign')
    ).add_to(m)

m.save('digit_map.html')
print("Map saved — open digit_map.html in your browser")
