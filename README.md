# CognitionLab — Student Performance Dashboard

CognitionLab is a full-stack web application that predicts student performance and visualizes cognitive insights.  
It allows educators and data teams to upload simple CSV files containing student metrics and instantly receive:

- Predicted assessment scores  
- Persona clustering (e.g. High-performer, Low-engagement, Consistent learners)  
- Interactive visual analytics (scatter, bar, radar charts, and tables)  



## Features

- **Upload & Predict**  
  - Upload a CSV file with student metrics (`student_id, name, class, comprehension, attention, focus, retention, engagement_time`).  
  - Backend model returns predicted assessment scores and persona labels.
  - Generates a file as well for faster testing

- **Analytics Dashboard**  
  - Scatter plots: attention vs predicted scores  
  - Bar charts: average predicted scores by persona  
  - Radar charts: persona profiles across cognitive dimensions  
  - Tabular results with top 200 predictions  

- **Modern UI/UX**  
  - Dark theme with glassmorphism cards  
  - Responsive design with Tailwind CSS v4  
  - Navigation bar for quick switching between Uploads and Analytics  

- **Backend API (FastAPI)**  
  - `/predict`: accepts uploaded CSV and returns predictions  
  - `/predict-sample`: returns predictions from a built-in sample dataset  



## Screenshots

<img width="1917" height="806" alt="image" src="https://github.com/user-attachments/assets/406a59e6-a738-422c-8072-7d6cd4c15971" />
<img width="1886" height="868" alt="image" src="https://github.com/user-attachments/assets/1a391b2b-1ccf-4465-9c07-39653489031b" />
<img width="1858" height="820" alt="image" src="https://github.com/user-attachments/assets/2af23060-30b0-4766-ad69-80d67bf0e818" />
<img width="1868" height="555" alt="image" src="https://github.com/user-attachments/assets/135c55c4-dfdd-453d-b616-a20e97e4fcd0" />

## Tech Stack

**Frontend**  
- [Next.js 14](https://nextjs.org/) (App Router)  
- [React](https://react.dev/)  
- [Tailwind CSS v4](https://tailwindcss.com/) for styling  
- [Recharts](https://recharts.org/) for data visualization  
- Axios for API communication


**Backend**  
- [FastAPI](https://fastapi.tiangolo.com/) for the API  
- Scikit-learn / ML model for predictions (mock/demo sample provided)  
- Python 3.10+  

Visit thie page: https://student-dashboard-fresh-git-main-aryah88s-projects.vercel.app/

