<div align="center">

# Earthquake Data Analysis Application

**A Python and Streamlit application that allows users to explore, analyse and manage earthquake data.**

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)

[Deployed Application](https://cw2-anvi.streamlit.app/)

[Demo Video](https://drive.google.com/file/d/1vVDVGAmtW-9I0ItlLQAvVATVVq-EvNL1/view?usp=sharing) 

<img src="docs/screenshot-dashboard.png" alt="Dashboard screenshot" width="800">

</div>

---

## About

This project is an earthquake data analysis application developed using Python and Streamlit. It uses data from the United States Geological Survey (USGS) API to collect earthquake information.

The application allows users to register, log in, view earthquake records, explore charts and statistics, and manage records. It also includes an AI chat feature using the Groq API.

## Features

- **User registration and login** – users can create an account and log in using bcrypt password hashing.
- **SQLite database** – stores user information and earthquake records. Users can add, view, update and delete records.
- **Data page** – allows users to view, search and explore earthquake records.It also uses an Earthquake class to display a summary of a selected earthquake and identify high-magnitude earthquakes.
- **Dashboard** – displays charts and statistics about earthquakes.
- **Manage page** – allows users to add new earthquake records, edit existing records and delete records.
- **Ask AI page** – allows users to ask questions using an AI assistant connected to the Groq API.
- **External data** – earthquake data is collected from the USGS API and loaded into the database.

## Tech Stack

| Area | Tools |
|---|---|
| Programming Language | Python 3.11+ |
| Web Application | Streamlit |
| Database | SQLite |
| Security | bcrypt, Streamlit secrets |
| Data Handling | pandas, requests |
| AI | Groq API, OpenAI Python library |
| Testing | pytest |

## Getting Started

**Prerequisites:** Python 3.11+ and Git.

Follow these steps to run the project on your computer.

```bash
# Download the project from GitHub
git clone https://github.com/Anvisrivastava-05/CST1510_CW2.git

# Open the project folder
cd CST1510_CW2

# Create a virtual environment
python -m venv .venv

# Activate the environment (Windows)
.venv\Scripts\activate

# Install the required libraries
pip install -r requirements.txt

# Fetch earthquake data
python fetch_data.py

# Load the data into the database
python load_data.py

# Start the Streamlit application
streamlit run main.py
```

## Configuration

The application uses a Groq API key for the AI chat feature.

The API key should be stored in a file called `secrets.toml` inside the `.streamlit` folder.

Example:

```toml
AI_API_KEY = "your-groq-api-key"
```

Make sure not to upload your API key or the `secrets.toml` file to GitHub.

## Usage

1. **Register** a new account and **log in**.
2. Open the **Data** page to view and search earthquake records and select an earthquake to see its summary.
3. Open the **Dashboard** page to explore charts and statistics.
4. Add, edit or delete records using the **Manage** page.
5. Open the **Ask AI** page to ask questions using the AI assistant.

<img src="docs/screenshot-login.png" alt="Login page" width="400"> <img src="docs/screenshot-chat.png" alt="Chat AI page" width="400">



## Project Structure

```text
CST1510_CW2/
│
├── main.py                  # Main application and login
│
├── pages/
│   ├── 1_Data.py            # Displays earthquake data
│   ├── 2_Dashboard.py       # Displays charts and statistics
│   ├── 3_Manage.py          # Manages earthquake records
│   └── 4_Ask_AI.py          # AI chat feature
│
├── app_model/
│   ├── __init__.py          # Package initialisation
│   ├── ai.py                # AI-related functions
│   ├── db.py                # Database connection
│   ├── schema.py            # Database tables
│   ├── users.py             # User registration and login
│   ├── records.py           # Earthquake class and record 
│   └── session.py           # User session management
│
├── DATA/
│   └── raw.csv              # Earthquake data
│
├── tests/
│   ├── test_ai.py           # AI tests
│   └── test_records.py      # Database and record tests
│
├── .streamlit/
│   └── secrets.toml         # API key (not uploaded to GitHub)
│
├── fetch_data.py            # Fetches data from USGS
├── load_data.py             # Loads data into SQLite
├── requirements.txt         # Project dependencies
├── .gitignore               # Files excluded from GitHub
└── README.md                # Project information
```

## Security

- User passwords are protected using bcrypt hashing instead of being stored as plain text.
- Passwords are salted to make password hashes more secure.
- Parameterised SQL queries are used to help prevent SQL injection.
- The Groq API key is stored separately in Streamlit secrets instead of being written directly in the Python code.
- Users must log in before accessing protected pages.
- Sensitive information such as API keys and the database file is excluded from GitHub using `.gitignore`.

## Testing

The application was tested using pytest to check its main functions.

A total of 13 tests passed successfully.

To run the tests, use:

```bash
python -m pytest

## Deployment (Optional)

The application can also be deployed using Streamlit Community Cloud.

To deploy the application:

1. Upload the project to GitHub.
2. Open [Streamlit Community Cloud](https://share.streamlit.io).
3. Create a new application and select the project repository.
4. Select `main.py` as the main file.
5. Add the Groq API key under **Settings → Secrets**.
6. Deploy the application and check that all pages are working.

## Author

**Anvi Srivastava** · Student ID: M01145515

[GitHub](https://github.com/Anvisrivastava-05)

Developed as part of **CST1510 – Middlesex University**.

## Acknowledgements

- **Data:** [United States Geological Survey (USGS)](https://earthquake.usgs.gov/fdsnws/event/1/) for providing earthquake data.
- **Libraries:** [Python](https://www.python.org/), [Streamlit](https://docs.streamlit.io/), [pandas](https://pandas.pydata.org/), [requests](https://docs.python-requests.org/en/latest/index.html), [bcrypt](https://pypi.org/project/bcrypt/) and [pytest](https://docs.pytest.org/).
- **AI Service:** [Groq](https://groq.com/).
- **Generative AI:** ChatGPT was used for debugging support, understanding code and guidance during project development.