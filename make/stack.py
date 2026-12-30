"""Tool tiles. Each opens the code where that tool is used. Some logos come from Simple Icons, the other icons are drawn here."""
import re
from kit import *
S = lambda p, w=1.9: f'<path d="{p}" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def logo(f): return f'<path d="{re.search(r" d=.([^\"]+)", (HERE / "icons" / f"{f}.svg").read_text())[1]}" fill="currentColor"/>'
CYL = "M4 6c0-4 16-4 16 0v12c0 4-16 4-16 0zM4 6c0 4 16 4 16 0"
TOOLS = [  # file, name, icon
 ("python","Python",logo("python")),("sql","SQL",S("M3 4h18v16H3zM3 9.500h18M3 14.700h18M9.500 9.500V20")),("pandas","pandas",logo("pandas")),("numpy","NumPy",logo("numpy")),("plotly","Plotly",logo("plotly")),
 ("scikit-learn","scikit-learn",logo("scikitlearn")),("lightgbm","LightGBM",S("M12 21v-6M12 15L6 10M12 15l6-5M6 10L3 5M6 10l3-5M18 10l-3-5M18 10l3-5")),("statsmodels","statsmodels",S("M2 20h20M3 17c5 0 5-13 9-13s4 13 9 13M12 4v13")),("shap","SHAP",S("M12 2v20M12 5h8M12 10H6M12 15h5M12 20H9",2.6)),("mlflow","MLflow",logo("mlflow")),
 ("postgresql","PostgreSQL",S(CYL+"M4 12c0 4 16 4 16 0")),("pgvector","pgvector",S("M4 20L20 4M13 4h7v7M4 20V10M4 20h10")),("duckdb","DuckDB",S("M3 12h4M10 6h11M10 12h11M10 18h11M3 6h4M3 18h4",2.4)),("dbt","dbt",S("M3 4h6v6H3zM15 14h6v6h-6zM6 10v7h9M9 7h9v7")),("airflow","Airflow",logo("apacheairflow")),
 ("docker","Docker",S("M3 13h5v5H3zM9.500 13h5v5h-5zM16 13h5v5h-5zM9.500 6h5v5h-5zM16 6h5v5h-5zM2 21.500h20",1.7)),("fastapi","FastAPI",logo("fastapi")),("nextjs","Next.js",logo("nextdotjs")),("react","React",logo("react")),("typescript","TypeScript",logo("typescript")),
 ("prophet","Prophet",S("M2 18c4 0 5-9 9-9 3 0 4 3 5 3M16 12l6-7M16 12l6-1M16 12l6 5M11 9v.1")),("huggingface","Hugging Face",logo("huggingface")),("pytest","pytest",logo("pytest")),("playwright","Playwright",S("M3 4l13 5.500l-5.500 2L8 17zM13 14l6 6")),("git","Git",logo("git"))]
NEXT = [("pytorch","PyTorch",logo("pytorch")),("tensorflow","TensorFlow",logo("tensorflow")),("langchain","LangChain",logo("langchain")),("rag","LLMs and RAG",S("M4 4h16v11H11l-5 5v-5H4zM8 8h8M8 11.500h5")),("opencv","OpenCV",logo("opencv")),
 ("spark","Spark",logo("apachespark")),("snowflake","Snowflake",logo("snowflake")),("aws","AWS",S("M7 18a5 5 0 0 1 0-10a6 6 0 0 1 11 1.500a4.300 4.300 0 0 1 0 8.500z")),("gcloud","Google Cloud",logo("googlecloud")),("actions","GitHub Actions",logo("githubactions")),
 ("tableau","Tableau",S("M12 7v10M7 12h10M12 1.500v4M12 18.500v4M1.500 12h4M18.500 12h4M5 4v3M3.500 5.500h3M19 17v3M17.500 18.500h3M19 4v3M17.500 5.500h3M5 17v3M3.500 18.500h3")),("powerbi","Power BI",S("M4 21v-7h4v7zM10 21V9h4v12zM16 21V3h4v18z")),("matplotlib","Matplotlib",S("M12 2a10 10 0 1 0 .01 0M12 12V2M12 12l8 6M12 12L3 15")),("streamlit","Streamlit",logo("streamlit")),("r","R",logo("r"))]
HUE = [("#8a1220",GOLD),("#8f4a34","#ffd2a4"),("#6e3042","#f2c3bd"),("#41616a","#cfe0e0"),("#5d6a4a","#dfe3c6")]   # ruby, sand, plum, ocean, sage
if __name__ == "__main__":
    for i, (f, name, ic) in enumerate(TOOLS):
        c, k = HUE[i % 5]
        card(f"tool-{f}", 164, 96, name, [(140, 6, 120, c, 1, 6 + i % 4), (20, 100, 80, c, .5, 8 + i % 3)], f'<g transform="translate(18 18) scale(1.25)" color="{k}">{ic}</g>' + type_(name, 18, 78, 17.5, CREAM, "bold"), r=14)
    for i, (f, name, ic) in enumerate(NEXT):
        card(f"next-{f}", 164, 60, name, [(150, 60, 90, HUE[i % 5][0], .55, 7 + i % 4)], f'<g transform="translate(14 20) scale(.84)" color="{HUE[i % 5][1]}">{ic}</g>' + type_(name, 43, 35.5, 14.5, CREAM, "bold"), r=30)
