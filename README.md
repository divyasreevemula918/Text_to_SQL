# Text-to-SQL using Google Gemini & Streamlit

A Streamlit application that converts natural language questions into SQL queries using Google's Gemini model and executes them on a SQLite database.

## Features

* Convert plain English questions into SQL queries.
* Execute generated SQL queries on a SQLite database.
* Interactive web interface built with Streamlit.
* Powered by Google's Gemini API.
* Easy to customize for different database schemas.

## Tech Stack

* Python
* Streamlit
* Google Gemini API
* SQLite
* python-dotenv

## Project Structure

```text
text_SQL/
│── app.py                 # Main Streamlit application
│── sqlite.py              # SQLite database creation and sample data
│── requirements.txt       # Project dependencies
│── .env                   # API key (not committed)
│── .gitignore
│── README.md
│── student.db             # SQLite database
└── venv/
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/text_SQL.git
cd text_SQL
```

### 2. Create a virtual environment

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your Gemini API Key

Create a `.env` file in the project root.

```env
GOOGLE_API_KEY=your_api_key_here
```

## Running the Application

Start the Streamlit app:

```bash
streamlit run app.py
```

The application will open in your browser, typically at:

```
http://localhost:8501
```

## Example Queries

Try asking questions such as:

* Show all students.
* List students with marks greater than 80.
* Count the total number of students.
* Show students from the Data Science department.
* Display the top 5 students by marks.

## How It Works

1. The user enters a question in natural language.
2. The prompt and question are sent to the Gemini model.
3. Gemini generates an SQL query.
4. The query is executed against the SQLite database.
5. The results are displayed in the Streamlit interface.

## Requirements

* Python 3.9 or later
* Google Gemini API Key
* Streamlit

## Notes

* Keep your API key private.
* Do not commit your `.env` file or virtual environment to GitHub.
* Ensure the database schema matches the prompt provided to the model for accurate SQL generation.

## Future Improvements

* Support MySQL and PostgreSQL.
* Query history.
* SQL query editor.
* Download results as CSV.
* User authentication.
* Database schema auto-detection.

## License

This project is licensed under the MIT License.

## Author

**Divya**

If you found this project useful, consider giving it a ⭐ on GitHub.
