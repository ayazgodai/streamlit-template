# AI-Powered Data Analysis Platform

A Streamlit-based web application that transforms your spreadsheets into smart insights. Upload your data, explore patterns, ask questions in natural language, and generate SQL queries without writing code.

## Features

- **Data Upload**: Upload CSV, Excel, or database files
- **Natural Language Queries**: Ask questions in plain English
- **SQL Query Builder**: Generate SQL queries automatically
- **Analytics Dashboard**: Visualize and analyze your data
- **Settings**: Configure your preferences and connections

## Project Structure

```
streamlit/
├── Home.py                 # Main landing page
├── pages/                  # Additional pages
│   ├── Data_Upload.py      # Data upload interface
│   ├── SQL_Query_Builder.py # SQL query generation
│   ├── Analytics_Dashboard.py # Data visualization
│   └── Settings.py         # Application settings
├── utils.py                # Shared utility functions
├── your_logo.png           # Application logo
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Installation

1. **Clone the repository** (if applicable):
   ```bash
   git clone <repository-url>
   cd streamlit
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**:
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. **Activate your virtual environment** (if not already activated)

2. **Run Streamlit**:
   ```bash
   streamlit run Home.py
   ```

3. **Open your browser** to the URL shown in the terminal (typically `http://localhost:8501`)

## Usage

1. **Navigate to Data Upload** to upload your data files
2. **Use SQL Query Builder** to generate queries using natural language
3. **View Analytics Dashboard** for visualizations and insights
4. **Adjust Settings** to configure your preferences

## Requirements

- Python 3.8 or higher
- Streamlit 1.52.0 or higher
- pandas 2.0.0 or higher
- numpy 1.24.0 or higher

## Development

To contribute to this project:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

[Add your license information here]

## Contact

[Add contact information here]

