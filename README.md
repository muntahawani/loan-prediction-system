Loan Prediction System

A Python-based data analysis and preprocessing project for loan prediction.  
This project demonstrates **data cleaning, preprocessing, and visualization** on loan datasets to understand applicant trends and loan approval patterns.

---

Features
- ✅ Load and explore training & test datasets
- ✅ Handle missing values with median/mode imputation
- ✅ Encode categorical variables (binary + one-hot encoding)
- ✅ Feature engineering (Income-to-Loan Ratio)
- ✅ Data visualization with histograms, boxplots, and scatterplots
- ✅ Clear project structure for scalability

---

Project Structure
```

loan\_prediction/
├── data/
│   ├── train.csv
│   ├── test.csv
├── src/
│   ├── main.py
│   ├── preprocessing.py
├── requirements.txt
├── README.md
├── .gitignore

````

---

Installation & Setup
1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/loan_prediction.git
   cd loan_prediction
````

2. Create and activate a virtual environment (recommended):

   ```bash
   python -m venv .venv
   .venv\Scripts\activate   # On Windows
   source .venv/bin/activate # On Linux/Mac
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

---

Usage

1. Place your datasets (`train.csv`, `test.csv`) in the `data/` folder.
2. Run the main script for visualization:

   ```bash
   python src/main.py
   ```
3. For preprocessing only:

   ```bash
   python src/preprocessing.py
   ```

---

Future Scope

* 🔮 Add a Machine Learning model for loan approval prediction
* 📊 Improve data visualization dashboards
* 🧪 Add unit tests and modularize pipeline

---

Contributing

Contributions are welcome!
Feel free to **fork this repo** and submit a pull request with improvements.

---

## 📧 Contact

Created by **Muntaha Wani**

* GitHub: [@muntahawani](https://github.com/muntahawani)
* LinkedIn: \[www.linkedin.com/in/muntaha-wani]

```

---


