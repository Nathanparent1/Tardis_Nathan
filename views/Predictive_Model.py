import streamlit as st
import pandas as pd
import joblib
from datetime import datetime


@st.cache_data
def load_data():
    return pd.read_csv('cleaned_dataset.csv')


@st.cache_resource
def load_prediction_model():
    return joblib.load('model.pkl')


df = load_data()
model = load_prediction_model()

international_stations = [
    'BARCELONA',
    'MADRID',                     
    'ZURICH',
    'ITALIE',
    'FRANCFORT',
    'GENEVE',
    'LAUSANNE',
    'STUTTGART'
]


def get_month(date):
    return date.month

def get_year(date):
    return date.year

def get_during_vacation(month):
    if month in [7, 8]:
        return True
    return False

def get_season(month):
    if month in [1, 2, 3]:
        return 'Winter'
    if month in [4, 5, 6]:
        return 'Spring'
    if month in [7, 8, 9]:
        return 'Summer'
    if month in [10, 11, 12]:
        return 'Autumn'
    
def get_service(departure_station, arrival_station):
    if departure_station in international_stations:
        return 'International'
    if arrival_station in international_stations:
        return 'International'
    return 'National'

def create_all_feature(df_predict):
    all_features = {
        'Date': df_predict['Date'].mode()[0],
        'Number of cancelled trains': df_predict['Number of cancelled trains'].median(),
        'Cancellation comments': df_predict['Cancellation comments'].mode()[0],
        'Number of trains delayed at departure': df_predict[
            'Number of trains delayed at departure'
        ].median(),
        'Average journey time': df_predict['Average journey time'].median(),
        'Number of scheduled trains': df_predict['Number of scheduled trains'].median(),
        'Average delay of late trains at departure': df_predict[
            'Average delay of late trains at departure'
        ].median(),
        'Average delay of all trains at departure': df_predict[
            'Average delay of all trains at departure'
        ].median(),
        'Departure delay comments': df_predict['Departure delay comments'].mode()[0],
        'Number of trains delayed at arrival': df_predict[
            'Number of trains delayed at arrival'
        ].median(),
        'Average delay of all trains at arrival': df_predict[
            'Average delay of all trains at arrival'
        ].median(),
        'Arrival delay comments': df_predict['Arrival delay comments'].mode()[0],
        'Number of trains delayed > 15min': df_predict[
            'Number of trains delayed > 15min'
        ].median(),
        'Average delay of trains > 15min (if competing with flights)': df_predict[
            'Average delay of trains > 15min (if competing with flights)'
        ].median(),
        'Number of trains delayed > 30min': df_predict[
            'Number of trains delayed > 30min'
        ].median(),
        'Number of trains delayed > 60min': df_predict[
            'Number of trains delayed > 60min'
        ].median(),
        'Pct delay due to external causes': df_predict[
            'Pct delay due to external causes'
        ].median(),
        'Pct delay due to infrastructure': df_predict[
            'Pct delay due to infrastructure'
        ].median(),
        'Pct delay due to traffic management': df_predict[
            'Pct delay due to traffic management'
        ].median(),
        'Pct delay due to rolling stock': df_predict[
            'Pct delay due to rolling stock'
        ].median(),
        'Pct delay due to station management and equipment reuse': df_predict[
            'Pct delay due to station management and equipment reuse'
        ].median(),
        'Pct delay due to passenger handling (crowding, disabled persons, connections)': df_predict[
            'Pct delay due to passenger handling (crowding, disabled persons, connections)'
        ].median(),
    }
    return all_features

def make_prediction(departure_station, arrival_station, date):
    month = get_month(date)
    year = get_year(date)
    
    user_inputs = {
        'Departure station': departure_station,
        'Arrival station': arrival_station,
        'Service': get_service(departure_station, arrival_station),
        'month': month,
        'year': year,
        'Season': get_season(month),
        'During vacation': get_during_vacation(month),
    }
    
    df_predict = df[(df['Month'].astype(int) == int(month)) | ((df['Departure station'] == departure_station) & (df['Arrival station'] == arrival_station))]

    all_features = create_all_feature(df_predict)

    full_row = all_features | user_inputs
    input_data = pd.DataFrame([full_row])

    for col in categorical_columns:
        if col in input_data.columns:
            input_data[col] = input_data[col].astype(object)

    prediction = model.predict(input_data)[0]
    return prediction, input_data

categorical_columns = [
        'Service',
        'Departure station',
        'Arrival station',
        'Arrival delay comments',
        'Season',
        'During vacation',
    ]

today = datetime.today().date()

st.header('Welcome to our prediction model!')

st.markdown(
    'Enter some informations about the prediction you want to do:'
)

with st.form('prediction_form'):
    c1, c2 = st.columns(2)

    with c1:
        departure_station = st.selectbox(
            'Departure Train station', options=sorted(df['Departure station'].unique()), index=None
        )
        
    with c2:
        arrival_station = st.selectbox(
            'Arrival Train station', options=sorted(df['Arrival station'].unique()), index=None
        )
            
    start_date = st.date_input('Start date', today)
    submit_btn = st.form_submit_button("Predict the delay")


if departure_station is None or arrival_station is None:
    submit_btn = False

verify_if_station_valid = df[(df["Departure station"] == departure_station) & (df["Arrival station"] == arrival_station)]

if verify_if_station_valid.empty and departure_station is not None:
    st.error("You have chosen a line that does not exist try a real one :)")
    submit_btn = False


if submit_btn:

    prediction, input_data = make_prediction(departure_station, arrival_station, start_date)    

    if prediction < 0:
        prediction = 0.0

    st.success(
        f'For the date of {start_date}, on this line we predict that there will be in average {prediction:.1f} min of delay.'
    )

    transformed_input = model[0].transform(input_data)
    
    predictions_of_all_trees = []
    for tree in model[-1].estimators_:
        predictions_of_all_trees.append(tree.predict(transformed_input)[0])
    
    serie = pd.Series(predictions_of_all_trees)
    lower_bound = serie.quantile(0.05)
    higher_bound = serie.quantile(0.95)

    st.write("The model has calculated a 90% prediction interval for your trip:")
        
    col_low, col_high = st.columns(2)
    col_low.write(f"The best case is {lower_bound:.1f} min")
    col_high.write(f"The worst case is {higher_bound:.1f} min")
    
    st.info(
        f"We can deduct here that even if our prediction is {prediction:.1f} min, the actual delay will be between {lower_bound:.1f} min and {higher_bound:.1f} min"
    )
    st.text('Right below you can discover what made our model predict this result:')
    
    importances = model[-1].feature_importances_
    feature_names = model.named_steps['preprocessor'].get_feature_names_out()
    importance_df = pd.DataFrame({
        'Feature': feature_names,
        'Importance': importances
    })
    importance_df = importance_df.sort_values(by='Importance', ascending=False)
    top_features = importance_df.head(10)
    
    st.bar_chart(top_features, y='Importance', x='Feature', sort="-Importance") 
    with st.expander('See the dataframe with all features'):
        st.dataframe(importance_df)


st.write("Here you can compare two days and see wich is the best:")
with st.form("Compare two predictions"):
    c1, c2 = st.columns(2)

    with c1:
        departure_station = st.selectbox(
            'Departure Train station', options=sorted(df['Departure station'].unique()), index=None
        )
        date_1 = st.date_input('First date', today)
        
    with c2:
        arrival_station = st.selectbox(
            'Arrival Train station', options=sorted(df['Arrival station'].unique()), index=None
        )
        date_2 = st.date_input('Second date', today)
        
    submit = st.form_submit_button("See wich date is the best")

if submit:

    prediction_1, _ = make_prediction(departure_station, arrival_station, date_1)
    prediction_2, _ = make_prediction(departure_station, arrival_station, date_2)

    if prediction_1 == prediction_2:
        st.info(f"Both date are the same, the delay predicted is {prediction_1:.1f}")
    if prediction_1 > prediction_2:
        st.success(f"The {date_2} is the best date to travel because the delay is {prediction_1 - prediction_2:.1f}min shorter")
    if prediction_1 < prediction_2:
        st.success(f"The {date_1} is the best date to travel because the delay is {prediction_2 - prediction_1:.1f}min shorter")
    if prediction_1 != prediction_2:
        st.info(f"The two values are respectively {date_1}: {prediction_1:.1f} and {date_2}: {prediction_2:.1f}")


c1, c2 = st.columns(2)

with c1:
    if st.button("CLEAR OUTPUT"):
        st.rerun()
with c2:
    if st.button("Return Home"):
        st.switch_page("views/homepage.py")