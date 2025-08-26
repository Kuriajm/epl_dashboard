# 🏆 EPL Dashboard – Streamlit App  

An interactive **English Premier League Dashboard** built with **Streamlit**, **Plotly**, and **Pandas**.  
It fetches live EPL data via API and presents:  

- ✅ Google-style **league table** with highlights (green = strong, red = weak).  
- ✅ **Analytics tabs** with interactive charts.  
- ✅ **Goals scored (descending)** & **Goals conceded (ascending)** order.  
- ✅ **Goal difference bar** for quick comparison.  
- ✅ **Error resilience** (API failure messages).  
- ✅ **10-minute caching** to reduce API hits.  

---

## 📸 Demo Screenshot  
*(Replace with your actual screenshot)*  
![EPL Dashboard Screenshot](https://user-images.githubusercontent.com/placeholder/epl-dashboard.png)

---

## 🚀 Features
- Stylish EPL-style standings table (green/red highlights).  
- Two analytics charts:  
  - ⚽ **Goals Scored vs Goals Conceded**  
  - 📊 **Goal Difference vs Points**  
- Auto-refresh every 10 minutes (cached).  
- Responsive design powered by **Streamlit + Plotly**.  

---

## 🛠️ Tech Stack
- [Streamlit](https://streamlit.io/) – UI & deployment  
- [Plotly Express](https://plotly.com/python/plotly-express/) – interactive charts  
- [Pandas](https://pandas.pydata.org/) – data wrangling  
- [Requests](https://docs.python-requests.org/) – API calls  
- [python-dotenv](https://github.com/theskumar/python-dotenv) – local env management  

---

## ⚙️ Installation & Setup  

### 1. Clone the repo  
```bash
git clone https://github.com/your-username/epl-dashboard.git
cd epl-dashboard
