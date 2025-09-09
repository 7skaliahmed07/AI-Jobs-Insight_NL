# AI Job Insights Netherlands

This project is an end-to-end machine learning application that explores job postings in the Netherlands. It shows how to collect data, clean it, train a model, and deploy an interactive dashboard. The project is designed as a strong portfolio piece for data-related jobs.

---

## What the project does

* Stores job postings in a database.
* Cleans job descriptions and extracts skills (like Python, SQL, Tableau).
* Trains a machine learning model to predict the type of job from its description.
* Displays an interactive dashboard where you can:

  * Browse all job postings.
  * Filter jobs by city.
  * See the most common skills in demand.
  * Paste a new job description and get a predicted job category.

---

## How it works (step by step)

1. **Data source**

   * We start with a CSV file of job postings (`jobs_sample_nl.csv`).
   * Each job has an ID, title, company, location, description, and salary.

2. **Database**

   * All jobs are stored in a SQLite database (`data.db`).
   * This simulates how real-world applications persist data.

3. **Processing**

   * Job descriptions are cleaned (lowercased, stripped, normalized).
   * Skills are extracted from the text and added as new columns.

4. **Model training**

   * Job titles are grouped into 5 main categories: Data Scientist, Machine Learning Engineer, Data Engineer, BI Analyst, Data Analyst (plus Other).
   * A TF-IDF + Logistic Regression pipeline is trained on job descriptions.
   * Accuracy is reported (with 1000 records, it reached about 0.61).

5. **Dashboard**

   * Built with Streamlit.
   * Lets you reload sample data, train/retrain the model, view jobs, filter by city, see top skills, and predict new job categories.

6. **Deployment**

   * Runs locally with `streamlit run app.py`.
   * Can be deployed for free on Streamlit Cloud.

---

## What I did

* Designed the workflow from data collection to deployment.
* Created sample job posting data for the Netherlands.
* Built a database layer with SQLite.
* Implemented text cleaning and skill extraction.
* Trained a machine learning model that predicts job categories.
* Improved the model by simplifying job categories and switching to Logistic Regression.
* Built an interactive dashboard with Streamlit.
* Tested the pipeline with 1000+ records.

---

## Current output

* A working dashboard where:

  * You can see all job postings in a table.
  * A bar chart shows the most in-demand skills.
  * You can paste any job description and get a predicted category.
* The trained model reaches about 61% accuracy on predicting categories from job descriptions.

---

## How to run

1. **Clone the project**

   ```bash
   git clone https://github.com/7skaliahmed07/AI-Jobs-Insight_NL
   cd AI-Job-Insights_NL
   ```

2. **Create a virtual environment (recommended)**

   ```bash
   conda create -n ai-job-insight python=3.10 -y
   conda activate ai-job-insight
   ```

   or with `venv`:

   ```bash
   python -m venv venv
   source venv/bin/activate   # macOS/Linux
   venv\Scripts\activate      # Windows
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Run the app**

   ```bash
   streamlit run app.py
   ```

5. **Interact with the dashboard**

   * Open the link shown in the terminal (usually `http://localhost:8501`).
   * Load sample data, train the model, explore jobs, and test predictions.

---

## Future improvements

* **Better data**: collect more real job postings (tens of thousands) for stronger results.
* **Balanced dataset**: make sure categories have roughly equal examples.
* **Advanced NLP**: use lemmatization, remove stopwords, or try embeddings (spaCy, fastText).
* **Transformers**: use pretrained models like BERT or Dutch-specific language models for higher accuracy.
* **Improved skill extraction**: replace keyword matching with entity recognition.
* **Enhanced dashboard**: add confusion matrix, per-category F1 scores, and job trend visualizations.

---

## Why it matters

This project demonstrates skills across the full data workflow:

* Data engineering (database setup, cleaning)
* Natural language processing
* Machine learning
* Model deployment
* Interactive dashboards

It also directly connects to the Dutch job market, making it relevant for recruiters and hiring managers in the Netherlands.
