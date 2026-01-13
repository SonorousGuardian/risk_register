# 📊 Risk Register Analytics Dashboard

[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)](https://streamlit.io/)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)](https://plotly.com/)

An interactive **Governance, Risk, and Compliance (GRC)** tool designed to visualize risk data from static CSV files. This dashboard transforms spreadsheet data into a dynamic **Risk Heat Matrix** and actionable analytics, helping Risk Owners and Analysts identify critical vulnerabilities instantly.

## 🚀 Key Features

* **Dynamic Data Upload**: Drag-and-drop support for CSV Risk Registers.
* **Interactive Filtering**: Slice data by `Risk Status` (Open, Closed, Mitigated) and `Risk Owner`.
* **Automated Risk Heat Matrix**: 
    * **Logic**: Uses a 5x5 grid (Impact vs. Likelihood).
    * **Visuals**: Background color represents **Criticality** (Green to Red), while the text represents the **Frequency** (Count) of risks in that bucket.
* **Real-time Analytics**:
    * Risks by Category (IT, Operations, Compliance, etc.).
    * Risks by Owner.
    * Detailed Scatter Plot mapping Impact vs. Likelihood with Risk Score sizing.
* **Data Transparency**: Integrated raw data viewer for detailed inspection.

## 🛠️ Tech Stack

* **Python**: Core logic.
* **Streamlit**: Web application framework.
* **Pandas**: Data manipulation and pivot tables.
* **Plotly Express & Graph Objects**: Interactive visualization and heatmaps.

## 📂 Data Structure

To use this dashboard, your CSV file must follow this standard Risk Register schema:

| Column Name | Type | Description |
| :--- | :--- | :--- |
| `Risk ID` | String | Unique Identifier (e.g., R-101) |
| `Title` | String | Short description of the risk |
| `Risk Owner` | String | Department or Person responsible |
| `Risk Category` | String | e.g., Security, Compliance, Operations |
| `Likelihood` | Int (1-5) | 1 (Rare) -> 5 (Almost Certain) |
| `Impact` | Int (1-5) | 1 (Negligible) -> 5 (Severe) |
| `Risk Score` | Int | Calculated: `Likelihood * Impact` |
| `Status` | String | e.g., Open, Closed, Mitigated |

## ⚙️ Installation & Usage

1.  **Clone the repository**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/risk-register-dashboard.git](https://github.com/YOUR_USERNAME/risk-register-dashboard.git)
    cd risk-register-dashboard
    ```

2.  **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```
    *(If you don't have a requirements.txt, run `pip install streamlit pandas plotly`)*

3.  **Run the application**
    ```bash
    streamlit run app.py
    ```

4.  **Access the Dashboard**
    The app will open automatically in your browser at `http://localhost:8501`.

## 🧠 Logic: The Heat Matrix
One of the core challenges in risk visualization is distinguishing between **Severity** and **Frequency**. This dashboard solves it by:
1.  **Calculating Severity:** The background color is mathematically generated using `Impact * Likelihood`. A cell at (5,5) is colored **Red (Score 25)**, while (1,1) is **Green (Score 1)**.
2.  **Calculating Frequency:** The number displayed inside the cell is the count of risks falling into that intersection.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!
1.  Fork the Project
2.  Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3.  Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4.  Push to the Branch (`git push origin feature/AmazingFeature`)
5.  Open a Pull Request

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

**Author:** [Your Name]  
**Portfolio:** [Link to your Portfolio]
