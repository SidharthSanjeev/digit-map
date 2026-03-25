import pandas as pd

df = pd.read_excel('DIGIT_Cohorts_Databases.xlsx', sheet_name=0)

df.columns = [
    'cohort_name', 'institution', 'lead_contact', 'conditions',
    'sample_size', 'phenotyping_depth', 'data_types', 're_contactable',
    'dataset_status', 'access_route', 'notes', 'source', 'commercial_partnership'
]

for col in df.columns:
    df[col] = df[col].apply(lambda x: x.strip() if isinstance(x, str) else x)
df['re_contactable'] = df['re_contactable'].replace('_', '')
df = df.replace('To confirm', '')
df = df.replace('To confirm - large representative UK-wide cohort', '')

coordinates = {
    'GLAD study (Genetic links to Anxiety and Depression)': (51.4736, -0.0899),
    'DATAMIND':                                             (51.6214, -3.9436),
    'CRIS (linked to DATAMIND)':                            (51.4679, -0.0888),
    'Our Future Health':                                    (53.4808, -2.2426),
    'Early Psychosis Cohort':                               (52.2053,  0.1218),
    'Mood disorders':                                       (51.7548, -1.2544),
}
df['latitude']  = df['cohort_name'].map(lambda name: coordinates.get(name, (None, None))[0])
df['longitude'] = df['cohort_name'].map(lambda name: coordinates.get(name, (None, None))[1])

# Add location
df['location'] = [
    'London',
    'Swansea Wales UK-wide',
    'London',
    'Manchester',
    'Cambridge',
    'Oxford',
]

synonyms = {
    'GLAD study (Genetic links to Anxiety and Depression)': 'genomics genetics DNA biobank anxiety depression mood',
    'DATAMIND':                   'genomics genetics EHR electronic health records mental health data hub',
    'CRIS (linked to DATAMIND)':  'london psychiatric records schizophrenia bipolar psychosis depression',
    'Our Future Health':          'genomics genetics biobank population cohort',
    'Early Psychosis Cohort':     'psychosis schizophrenia first episode cambridge',
    'Mood disorders':             'depression TRD treatment resistant oxford bipolar',
}
df['synonyms'] = df['cohort_name'].map(synonyms).fillna('')

df['combined_text'] = (
    df['cohort_name'].fillna('') + ' ' +
    df['institution'].fillna('') + ' ' +
    df['conditions'].fillna('') + ' ' +
    df['phenotyping_depth'].fillna('') + ' ' +
    df['data_types'].fillna('') + ' ' +
    df['dataset_status'].fillna('') + ' ' +
    df['location'].fillna('') + ' ' +
    df['synonyms'].fillna('')
)

df.to_csv('cohorts.csv', index=False)
print("Done — cohorts.csv saved")
print(f"Shape: {df.shape[0]} rows, {df.shape[1]} columns")

