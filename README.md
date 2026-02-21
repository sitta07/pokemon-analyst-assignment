# Pokémon Data Analyst & ML Engineer Assignment

This repository contains the solution for the Data Analyst / ML Engineer take-home assignment. The project covers the end-to-end data lifecycle: Data Cleaning, Exploratory Data Analysis (EDA), Algorithmic Problem Solving, Machine Learning, and API Deployment.

## Project Pipeline Architecture

The flowchart below illustrates the end-to-end data pipeline of this assignment, from raw data processing to the final Dockerized API deployment.

```mermaid
graph TD
    subgraph 1. Data Processing
        A[Raw Excel Data <br> Pokedex & TypeChart] --> B[Q1: Data Cleaning & EDA <br> Handling parsing & missing values]
    end

    subgraph 2. Analysis & Algorithms
        B --> C[Q2: Strategic Team Building <br> Greedy Algorithm for 94% Coverage]
        B --> D[Q3: ML Modeling <br> Random Forest vs PyTorch Benchmarking]
    end

    subgraph 3. MLOps & Deployment
        D -->|Best Model Extract| E[legendary_model.pkl <br> & feature_scaler.pkl]
        E --> F[⚡ Q4: FastAPI Service <br> /predict_legendary Endpoint]
        F -->|Containerization| G[Docker Container <br> Ready for Production]
    end
```

## 📁 Project Structure

- `data/` : Contains the raw datasets (`Pokedex.xlsx`, `PokemonTypeChart.xlsx`).
- `notebooks/` : Jupyter notebooks containing the analysis and models (Q1 - Q3).
- `models/` : Saved serialized models and scalers (`.pkl`).
- `main.py` : FastAPI application for the Legendary prediction endpoint (Q4).
- `Dockerfile` : Containerization setup for the API (Bonus).
- `requirements.txt` : Python dependencies.

---

## How to Run (วิธีการรันโปรเจกต์)

You can run this project in two ways: using a standard **Local Python Environment** or via **Docker**.

### Option 1: Local Python Environment (Standard Way)

**1. Clone the repository and navigate to the directory:**
```bash
git clone https://github.com/sitta07/pokemon-analyst-assignment.git
cd pokemon-analyst-assignment
```

**2. Create and activate a virtual environment:**
```bash
python3 -m venv .venv
source .venv/bin/activate  # For Mac/Linux
# .venv\Scripts\activate   # For Windows
```

**3. Install dependencies:**
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**4. Run the Analysis (Q1 - Q3):**
Open the notebooks/ directory and run the Jupyter Notebooks sequentially:

01_exploratory_data_analysis.ipynb

02_strategic_team_building.ipynb

03_predicting_legendary.ipynb (This will save the model to /models)

**5. Run the FastAPI Server (Q4):**
Start the API server to serve the Machine Learning model:

```bash
uvicorn main:app --reload
```
Once running, open your browser and go to http://127.0.0.1:8000/docs to test the API via the interactive Swagger UI.

------

### Option 2: Docker (The Bonus / MLOps Way) 🐳
If you have Docker installed, you can spin up the API server without setting up a local Python environment.

**1. Build the Docker Image:**

```bash
docker build -t pokemon-api .
```

**2. Run the Docker Container:**

```bash
docker run -p 8000:8000 pokemon-api
```
**3. Test the API:**

Navigate to http://127.0.0.1:8000/docs to access the Swagger UI and test the /predict_legendary endpoint.

**Example Test**
```bash
{
  "hp": 106,
  "attack": 110,
  "defense": 90,
  "special_attack": 154,
  "special_defense": 90,
  "speed": 130,
  "total_points": 680,
  "base_experience": 306,
  "height": 20,
  "weight": 1220
}
```