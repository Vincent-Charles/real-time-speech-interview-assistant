"""Streamlit entry point for the Real-Time Speech Interview Assistant."""

from src.utils import project_title


def main() -> None:
    try:
        import streamlit as st
    except ImportError as exc:
        raise RuntimeError("Streamlit is required to run the demo UI. Install requirements.txt.") from exc

    st.set_page_config(page_title=project_title(), layout="wide")
    st.title(project_title())
    st.info("Project bootstrap complete. Full UI is implemented in Phase 7.")


if __name__ == "__main__":
    main()

