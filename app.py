import streamlit as st
import pandas as pd
import numpy as np
#fgfg   
def main():
    st.set_page_config(page_title="Streamlit AWS Docker", page_icon="🚀")
    
    st.title("My Awesome Streamlit App")
    st.write("Welcome to this Streamlit application, ready to be deployed to AWS via Docker!")

    st.header("Some Random Data")
    chart_data = pd.DataFrame(
        np.random.randn(20, 3),
        columns=['a', 'b', 'c']
    )
    st.line_chart(chart_data)

    st.sidebar.title("Configuration")
    st.sidebar.info("This is a simple sidebar")

if __name__ == "__main__":
    main()
