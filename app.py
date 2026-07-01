import os
import sqlite3
from dotenv import load_dotenv
load_dotenv()
import streamlit as st
import google.generativeai as genai
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
def get_gemini_response(question,prompt):
    model=genai.GenerativeModel("gemini-2.5-flash")
    response=model.generate_content([prompt, question])
    return response.text
def read_sql_query(sql,db):
    conn=sqlite3.connect(db)
    cur=conn.cursor()
    cur.execute(sql)
    rows=cur.fetchall()
    conn.commit()
    conn.close()
    for row in rows:
        print(row)
    return rows
prompt = """
You are an expert in converting English questions to SQL queries.

The SQL database has the name STUDENT and has the following columns:
NAME, CLASS, SECTION, MARKS.

Example 1:
Question: How many entries of records are present?
SQL:
SELECT COUNT(*) FROM STUDENT;

Example 2:
Question: Tell me all the students studying in Datascience class?
SQL:
SELECT * FROM STUDENT WHERE CLASS="Datascience";

Return only the SQL query.
Do not include ``` or the word sql in the output.
"""
st.set_page_config(page_title="I can Retrive any SQL query")
st.header("Gemini App to Retrive SQL Data")
questions=st.text_input("Input:",key="input")
submit=st.button("Ask the question")
if submit:
    response=get_gemini_response(questions,prompt)
    print(response)
    data=read_sql_query(response,"student.db")
    st.subheader("The Response is")
    for row in data:
        print(row)
        st.header(row)