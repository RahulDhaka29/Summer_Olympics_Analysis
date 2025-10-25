# 🏅 Olympics Data Analysis Dashboard

## 🌍 Overview
This project provides an **interactive dashboard** for exploring the history of the **Summer Olympic Games**, spanning **120 years** of data.  
It allows users to analyze **medal tallies**, observe **performance trends**, and explore **country-wise** and **athlete-wise** insights.  

The application is built using **Python**, leveraging **Pandas** for data manipulation and **Streamlit**, **Plotly**, **Seaborn**, and **Matplotlib** for creating interactive visualizations.

---

## 🗂️ Dataset

- **Source:** [120 years of Olympic history: athletes and results - Kaggle](https://www.kaggle.com/heesoo37/120-years-of-olympic-history-athletes-and-results)  
- **Description:** Contains historical data about Olympic athletes, including demographics (Name, Sex, Age, Height, Weight, Team/NOC), event details (Games, Year, Sport, City, Event), and medals (Gold/Silver/Bronze).  
- **Additional File:** Maps NOC (National Olympic Committee) abbreviations to country/region names.

**Files Used:**
```
athlete_events.csv
noc_regions.csv
```

---

## 📊 Features & Analysis

### 🥇 Medal Tally
- View **overall medal counts** for all countries across all years.  
- Filter medal standings by:
  - Specific **Olympic Year**
  - Specific **Country**
- Display **Gold, Silver, Bronze, and Total** medals dynamically.

### 🌐 Overall Analysis
- Display top statistics: **Total Editions, Hosts, Sports, Events, Nations, Athletes**
- Visualize key trends over time:
  - Number of **Participating Nations** per year
  - Number of **Events** per year
  - Number of **Athletes** per year
- **Heatmap:** Events hosted by each sport across different Olympic years

### 🇨🇦 Country-wise Analysis
- Select a **country** to view its performance over the years  
- Line chart of the country’s **medal count trend**
- Table of **Top 10 most successful athletes** from that country
- **Heatmap** of medals won by sport and year

### 🧍 Athlete-wise Analysis
- **Distribution plots** showing age distribution of all athletes vs. medalists (Gold, Silver, Bronze)
- **Age distribution** comparison of Gold medalists across various sports
- **Scatter plot** of Height vs. Weight, filterable by sport and gender
- **Line chart** showing male vs. female participation trends over time

---

## 🧠 Technologies Used

- **Python** — Core programming language  
- **Pandas** — Data manipulation and analysis  
- **NumPy** — Numerical operations  
- **Streamlit** — Building the interactive dashboard  
- **Plotly Express & Figure Factory** — Interactive visualizations  
- **Seaborn & Matplotlib** — Static visualizations and heatmaps  

---

## 📁 Project Structure

```
.
├── athlete_events.csv          # Main dataset
├── noc_regions.csv             # NOC-to-region mapping
├── Olympics-analysis.ipynb     # Jupyter Notebook for exploration (optional)
├── preprocessor.py             # Data preprocessing functions
├── helper.py                   # Helper functions for analysis & visualization
├── app.py                      # Streamlit dashboard file
└── README.md                   # Project documentation
```

---

## ⚙️ Setup & Installation

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd <your-repo-name>
```

### 2. Create a Virtual Environment (Recommended)
```bash
python -m venv venv
# Activate it
# On Windows:
.env\Scriptsctivate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```
> You can create this file using:
> ```bash
> pip freeze > requirements.txt
> ```

---

## 🚀 Usage

### Step 1: Ensure Data Files Are Present
Make sure `athlete_events.csv` and `noc_regions.csv` are in the same directory as `app.py`.

### Step 2: Run the Streamlit App
```bash
streamlit run app.py
```

Once launched, the dashboard will open in your default browser (typically at `http://localhost:8501`).

---

## 📦 Essential Libraries

- `pandas`  
- `numpy`  
- `streamlit`  
- `plotly`  
- `seaborn`  
- `matplotlib`  

---

## 💡 Future Enhancements

- Add **Winter Olympics** data for a complete overview  
- Include **medal prediction models** using Machine Learning  
- Add **interactive filters** for gender, sport type, and time range  
- Integrate **country flag visuals** and dynamic map charts  

---

## 🏁 Conclusion

The **Olympics Data Analysis Dashboard** offers an insightful and interactive way to explore over a century of Olympic history.  
It helps uncover **performance trends, country dominance, and athlete achievements** in a visually appealing and data-driven manner.

---

**Developed by:** *[Rahul Dhaka]*  
**Domain:** Data Analytics / Sports Analytics  
**Tools:** Python · Pandas · Streamlit · Plotly · Seaborn · Matplotlib

## 📜 License

This project is open-source and available under the [MIT License](LICENSE).
