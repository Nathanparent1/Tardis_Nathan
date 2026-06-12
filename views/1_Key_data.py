import streamlit as st
import pandas as pd


@st.cache_data
def load_data():
    return pd.read_csv("cleaned_dataset.csv")


df = load_data()

st.header("Key performance indicators")

target_col = "Average delay of late trains at arrival"
avg_delay = df[target_col].mean()
total_trips = int(df["Number of scheduled trains"].sum())
cancel_rate = (df["Number of cancelled trains"].sum() / total_trips) * 100
punctuality_rate = (df[target_col] <= 5).mean() * 100

avg_dep_delay = df["Average delay of all trains at departure"].mean()
major_delays = int(df["Number of trains delayed > 15min"].sum())

st.markdown(
    """
<style>
.kpi-minimal {
    text-align: left;
    border-right: 1px solid #E0E0E0;
    padding-right: 5px;
}
.kpi-minimal-last {
    text-align: left;
}
.kpi-min-label {
    font-size: 14px;
    color: #757575;
}
.kpi-min-value {
    font-size: 32px;
    color: #0055A5;
    font-weight: bold;
    margin-top: 5px;
}
</style>
""",
    unsafe_allow_html=True,
)

row1_col1, row1_col2, row1_col3 = st.columns(3)
with row1_col1:
    st.markdown(
        f'<div class="kpi-minimal"><div class="kpi-min-label">Scheduled trains</div><div class="kpi-min-value">{total_trips:,}</div></div>',
        unsafe_allow_html=True,
    )
with row1_col2:
    st.markdown(
        f'<div class="kpi-minimal"><div class="kpi-min-label">Cancellation rate</div><div class="kpi-min-value">{cancel_rate:.2f}%</div></div>',
        unsafe_allow_html=True,
    )
with row1_col3:
    st.markdown(
        f'<div class="kpi-minimal-last"><div class="kpi-min-label">Punctuality rate (< 5min)</div><div class="kpi-min-value">{punctuality_rate:.1f}%</div></div>',
        unsafe_allow_html=True,
    )

st.write("")

row2_col1, row2_col2, row2_col3 = st.columns(3)
with row2_col1:
    st.markdown(
        f'<div class="kpi-minimal"><div class="kpi-min-label">Average delay at departure</div><div class="kpi-min-value">{avg_dep_delay:.1f} min</div></div>',
        unsafe_allow_html=True,
    )
with row2_col2:
    st.markdown(
        f'<div class="kpi-minimal"><div class="kpi-min-label">Major delays (> 15min)</div><div class="kpi-min-value">{major_delays:,}</div></div>',
        unsafe_allow_html=True,
    )
with row2_col3:
    st.markdown(
        f'<div class="kpi-minimal-last"><div class="kpi-min-label">Average delay at arrival</div><div class="kpi-min-value">{avg_delay:.1f} min</div></div>',
        unsafe_allow_html=True,
    )

st.markdown("---")

st.header("Custom statistics analysis")

available_filters = {
    "Season": "Season",
    "Departure Station": "Departure station",
    "Arrival Station": "Arrival station",
}

c_filter, c_val = st.columns(2)

with c_filter:
    selected_label = st.selectbox("Select a filter category:", list(available_filters.keys()))
    filter_col = available_filters[selected_label]

with c_val:
    unique_values = sorted(df[filter_col].dropna().unique())
    selected_val = st.selectbox(f"Select a value for {selected_label}:", unique_values)

filtered_df = df[df[filter_col] == selected_val]

if not filtered_df.empty:
    f_total_trips = int(filtered_df["Number of scheduled trains"].sum())
    
    if f_total_trips > 0:
        f_cancel_rate = (filtered_df["Number of cancelled trains"].sum() / f_total_trips) * 100
    else:
        f_cancel_rate = 0.0
        
    f_avg_delay = filtered_df[target_col].mean()
    f_punctuality_rate = (filtered_df[target_col] <= 5).mean() * 100
    f_avg_dep_delay = filtered_df["Average delay of all trains at departure"].mean()
    f_major_delays = int(filtered_df["Number of trains delayed > 15min"].sum())

    st.markdown(f"Statistics for {selected_label}: **{selected_val}**")

    frow1_col1, frow1_col2, frow1_col3 = st.columns(3)
    with frow1_col1:
        st.markdown(
            f'<div class="kpi-minimal"><div class="kpi-min-label">Scheduled trains</div><div class="kpi-min-value">{f_total_trips:,}</div></div>',
            unsafe_allow_html=True,
        )
    with frow1_col2:
        st.markdown(
            f'<div class="kpi-minimal"><div class="kpi-min-label">Cancellation rate</div><div class="kpi-min-value">{f_cancel_rate:.2f}%</div></div>',
            unsafe_allow_html=True,
        )
    with frow1_col3:
        st.markdown(
            f'<div class="kpi-minimal-last"><div class="kpi-min-label">Punctuality rate (< 5min)</div><div class="kpi-min-value">{f_punctuality_rate:.1f}%</div></div>',
            unsafe_allow_html=True,
        )

    st.write("")

    frow2_col1, frow2_col2, frow2_col3 = st.columns(3)
    with frow2_col1:
        st.markdown(
            f'<div class="kpi-minimal"><div class="kpi-min-label">Average delay at departure</div><div class="kpi-min-value">{f_avg_dep_delay:.1f} min</div></div>',
            unsafe_allow_html=True,
        )
    with frow2_col2:
        st.markdown(
            f'<div class="kpi-minimal"><div class="kpi-min-label">Major delays (> 15min)</div><div class="kpi-min-value">{f_major_delays:,}</div></div>',
            unsafe_allow_html=True,
        )
    with frow2_col3:
        st.markdown(
            f'<div class="kpi-minimal-last"><div class="kpi-min-label">Average delay at arrival</div><div class="kpi-min-value">{f_avg_delay:.1f} min</div></div>',
            unsafe_allow_html=True,
        )
else:
    st.warning("No data available for the selected filter combination.")

st.markdown("---")