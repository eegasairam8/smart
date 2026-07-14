# SmartCampus 🎓

SmartCampus is a complete, full-stack campus operations dashboard designed to manage students, courses, attendance, timetables, and notification bulletins. It features a modern, high-fidelity responsive UI with glassmorphism styling, a clean JSON file-based database architecture, and secure hashed user authentication using bcrypt.

---

## 🛠️ Technology Stack

- **Frontend/Backend**: Python 3.11, Streamlit
- **Theme**: Custom Vanilla CSS with Bootstrap Icons
- **Database**: Local JSON files (`database/users.json`, `database/campus.json`)
- **Authentication**: Streamlit Session State & secure bcrypt password hashing
- **Data Handling**: Pandas & Plotly Express (interactive analytics charts)
- **Environment Configuration**: python-dotenv

---

## 📂 Project Structure

```text
SmartCampus/
│
├── app.py                    # App entry point, session setup & security routing
├── requirements.txt          # Python library dependencies
├── .env                      # Application environment configurations
├── .env.example              # Template config for environment parameters
├── README.md                 # Deployment & development instructions
│
├── .streamlit/
│   └── config.toml           # Streamlit theme & sidebar override configs
│
├── assets/
│   ├── logo.png              # Campus branding vector logo asset
│   └── styles.css            # Custom glassmorphic styling sheet
│
├── database/
│   ├── users.json            # User account records (bcrypt hashed credentials)
│   └── campus.json           # Campus data (students, courses, timetables, logs)
│
├── pages/
│   ├── Login.py              # Login interface with show/hide and validations
│   ├── Register.py           # Registration with email/ID duplicate protection
│   ├── Dashboard.py          # Interactive widgets, lists, actions & analytics
│   ├── Profile.py            # Account field management & password updating
│   └── Settings.py           # Preference switches & masked environment configurations
│
└── utils/
    ├── auth.py               # Bcrypt password crypt and logout session controllers
    ├── database.py           # CRUD operations and file writers
    ├── helpers.py            # Reusable HTML layout injectors and KPI cards
    └── config.py             # dotenv loader and path resolver
```

---

## 🚀 Getting Started

### 1. Prerequisites
Ensure you have **Python 3.11+** installed on your system.

### 2. Installation
Clone the repository, navigate into the project directory, and install dependencies:
```bash
pip install -r requirements.txt
```

### 3. Environment Setup
Rename `.env.example` to `.env` or create a new `.env` file in the root folder with the following variables:
```ini
API_KEY=YOUR_API_KEY_HERE
APP_NAME=SmartCampus
SECRET_KEY=CHANGE_THIS_SECRET_KEY_FOR_SECURITY
DATABASE_PATH=database/users.json
```

### 4. Running the Application
Launch the Streamlit web server:
```bash
streamlit run app.py
```

### 5. Accessing the Application
Once running, open your web browser to the local address provided (typically `http://localhost:8501`).

#### Default Credentials:
- **Email**: `admin@example.com`
- **Password**: `AdminPassword123`

---

## ☁️ Deployment

SmartCampus is fully production-ready and fully compatible with the following hosting platforms:

### 🎈 Streamlit Community Cloud
1. Push this project folder to a GitHub repository.
2. Log in to [Streamlit Community Cloud](https://share.streamlit.io/).
3. Connect your repository and select `app.py` as the main entrypoint.
4. Paste the variables from `.env` into the Streamlit deployment Advanced Settings under **Secrets**:
   ```toml
   API_KEY = "YOUR_API_KEY_HERE"
   APP_NAME = "SmartCampus"
   SECRET_KEY = "CHANGE_THIS_SECRET_KEY_FOR_SECURITY"
   DATABASE_PATH = "database/users.json"
   ```
5. Click deploy.

### 🚀 Render / Railway
Deploy using a Python template or Dockerfile:
- **Start Command**: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`
- Add the configuration values listed in `.env` as application Environment Variables on the platform dashboard.
