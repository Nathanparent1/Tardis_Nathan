# TARDIS 🚄 - PREDICTING THE UNPREDICTABLE

Welcome to the project Tardis that consists of improving the efficiency of train travel across the country. With this project you will be able to analyze historical train delay data, discover patterns, and try our predictive model able to forecast delays before they happen.
---

## How is the project composed ?

The repository looks like this :

```text
├── tardis_eda.ipynb      # Analyze and cleaning of the data
├── cleaned_dataset.csv   # The result of the cleaning so the data cleaned
├── tardis_model.ipynb    # The creation of the model
├── model.joblib          # The model himself
├── tardis_dashboard.py   # The interactive dashboard
├── requirements.txt      # List of all python needing
└── README.md             # This file
```

## Features 

In this prorject you will be able to do a lot of different things. Firstly you will find the tardis_eda.ipynb in this file you will see how we cleaned our dataset. You will see what decisions we've made and why. You will also findout graphs and analyses to have a better understanding of the topic. Then in a seconde time you will look for the tardis_model.ipynd that is a model we have built to predict the delay. Just like the first file you will see how we've worked and how we've been thinking. In last time you will have the streamlit dashboard that summup all the previous files.

## Installing and using the project

### Installing

First you have to clone the project and then go inside the repository:
```bash
git clone git@github.com:EpitechPGE1-2025/G-AIA-210-LIL-2-1-tardis-4.git
cd G-AIA-210-LIL-2-1-tardis-4/
```

You will be able to read and use our two jupyter notebooks but before that you will need some requirements so please execute the command below this text:

```bash
pip install -r requirement.txt
```

### Using

For using your dataset it has to be called **dataset.csv** this will be needed for the jupyter notebooks.

To execute the dashboard you will have to execute this command and the **ctr + click** on the local host link.

```bash
streamlit run tardis_dashboard.py
```