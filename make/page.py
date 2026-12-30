"""Writes the README. Every used tool links to the code in Curavista that uses it."""
from stack import TOOLS, NEXT
from kit import ART, HERE
C = "https://github.com/shivani-sreejith-work/curavista"; DEMO = "https://shivani-sreejith-work.github.io/curavista/"
M = "step3_models"
CODE = {"python": M, "sql": "step2_store/questions", "pandas": "step1_collect_clean/1_hospital.py", "numpy": f"{M}/3d_matching_and_notes/matching.py", "plotly": "step6_front_end/components/analyst/Landscape.tsx",
 "scikit-learn": f"{M}/3b_patient_risk/risk.py", "lightgbm": f"{M}/3a_forecast/lightgbm_model.py", "statsmodels": f"{M}/3a_forecast/classic.py", "shap": f"{M}/3b_patient_risk/risk.py", "mlflow": "step4_model_choice/track.py",
 "postgresql": "step5_back_end/security.sql", "pgvector": f"{M}/3d_matching_and_notes/notes_search.py", "duckdb": "step6_front_end/lib/duckdb.ts", "dbt": "dbt/models", "airflow": "airflow/curavista_weekly.py",
 "docker": "docker-compose.yml", "fastapi": "step5_back_end/api.py", "nextjs": "step6_front_end/app", "react": "step6_front_end/components", "typescript": "step6_front_end/lib/forecast.ts",
 "prophet": f"{M}/3a_forecast/classic.py", "huggingface": f"{M}/3a_forecast/chronos_model.py", "pytest": "step5_back_end/test_api.py", "playwright": "step6_front_end/tests", "git": ""}
SITE = dict(pytorch="https://pytorch.org", tensorflow="https://www.tensorflow.org", langchain="https://www.langchain.com", rag="https://huggingface.co/learn/llm-course", opencv="https://opencv.org", spark="https://spark.apache.org", snowflake="https://www.snowflake.com", aws="https://aws.amazon.com", gcloud="https://cloud.google.com", actions="https://docs.github.com/actions", tableau="https://www.tableau.com", powerbi="https://powerbi.microsoft.com", matplotlib="https://matplotlib.org", streamlit="https://streamlit.io", r="https://www.r-project.org")
def code(p):
    p = p.strip("/"); return C if not p else f"{C}/{'blob' if '.' in p.split('/')[-1] else 'tree'}/main/{p}"
img = lambda f, w, alt, link: f'<a href="{link}"><img src="art/{f}.svg" width="{w}" alt="{alt}"></a>'
tools = "\n".join(img(f"tool-{f}", 164, name, code(CODE[f])) for f, name, _ in TOOLS)
nxt = "\n".join(img(f"next-{f}", 164, name, SITE[f]) for f, name, _ in NEXT)
answer = '<a href="' + DEMO + '"><img src="art/game-answer.svg" width="842" alt="It got emptier. The model said 74.5 percent of beds, and it really was 72.6 percent."></a>'
stl = (ART / "winter.stl").read_text()
(HERE.parent / "README.md").write_text(f'''<div align="center">

{img("banner", "100%", "Shivani Sreejith, AI/ML and Data Science Engineer. Each glowing line is one state's flu winter, from real CDC data.", DEMO)}

{img("go-demo", 197, "Live demo", DEMO)}
{img("go-code", 197, "Read the code", C)}
{img("go-3d", 197, "Turn it in 3D", "art/winter.stl")}

{img("about", 498, "I build models that see the week ahead. Forecasting, machine learning and full web apps.", C)}
{img("data", 340, "17,270 weekly hospital reports from the CDC, cleaned and tested", code("step1_collect_clean"))}
{img("curavista", 842, "Curavista: see which weeks a hospital will be short of staff, and fix them before they come. Open the live demo.", DEMO)}
{img("race", 498, "Seven forecasts raced. LightGBM won with an average miss of 1.67 percentage points, against 1.95 for guessing that nothing changes.", code(M + "/3a_forecast"))}
{img("tests", 340, "55 tests. Some of them try to break in and read another hospital's rows. They can't.", code("step5_back_end/test_api.py"))}

### Your turn

{img("game", 842, "Texas, 14 February 2026: 75.8 percent of hospital beds are in use. What happens in the next four weeks?", DEMO)}

**Four weeks later, are the hospitals fuller or emptier? Pick one.**

</div>

<details>
<summary><b>Fuller.</b> It's still winter.</summary>
<br>

Not this time. The wave was already on its way out, and the model saw it coming, though it fell even further than the model said.

{answer}
</details>

<details>
<summary><b>About the same.</b> Nothing changes that fast.</summary>
<br>

Close, and hard to beat: "nothing changes" is the guess every model has to do better than. Here, LightGBM did.

{answer}
</details>

<details>
<summary><b>Emptier.</b> The wave is over.</summary>
<br>

You got it, and so did the model. It called the direction, but not how far it would fall.

{answer}
</details>

<details>
<summary><b>Now hold the winter in your hands.</b> The banner as a 3D model: drag to turn it, scroll to zoom.</summary>
<br>

Left to right is November to April. Front to back are the states, two in each row. The height is flu. You can also [open it on its own page](art/winter.stl).

```stl
{stl}```

</details>

<div align="center">

### What I built it with

Press any tile to open the code where I used it.

{tools}

### Up next

{nxt}

<sub>Everything here is drawn from real numbers in <a href="{C}">Curavista</a>. The patients in it are made up. <a href="make">See how this page is made</a>.</sub>

</div>
''')
