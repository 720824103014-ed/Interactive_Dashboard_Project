"""Run full pipeline: generate -> clean -> EDA."""
from src.generate_data import generate
from src.clean_data import clean
from src.eda import run_eda

if __name__ == "__main__":
    generate()
    clean()
    run_eda()
    print("\n✅ Pipeline complete. Launch dashboard with:  streamlit run app.py")
