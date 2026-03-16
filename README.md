# LinkedIn Post Generator using Llama 3.2

This project is a Generative AI application that generates LinkedIn posts based on a given topic and writing style. It uses the Llama 3.2 open-source large language model integrated with LangChain and deployed through a Streamlit interface.

The application allows users to input a topic and select a tone or style, and the model generates a structured LinkedIn post.

---

## Tech Stack

- Python
- Llama 3.2 (LLM)
- LangChain
- Streamlit
- Groq Cloud (LLM inference)

---

## Features

- Generate LinkedIn posts automatically
- Select topic and writing style
- Interactive UI using Streamlit
- Fast inference using Groq API
- Prompt engineering with LangChain

---

## Project Architecture

User Input → Streamlit UI  
↓  
LangChain Prompt Template  
↓  
Llama 3.2 via Groq API  
↓  
Generated LinkedIn Post Output


### 1. Clone the repository
