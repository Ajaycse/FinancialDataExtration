import streamlit as st
import pandas as pd
import re

st.set_page_config(layout="wide")
st.title("News Article Financial Extractor")

# Split screen: left for input, right for output
left_col, right_col = st.columns([2, 1])

with left_col:
    article_text = st.text_area("Paste the news article here:", height=400)

    if st.button("Extract"):
        # Dummy extraction logic: use regex or other method here
        measures = {
            "Company Name": re.search(r"\b(Meta|Apple|Google|Amazon|Microsoft)\b", article_text),
            "Revenue": re.search(r"\$[\d.,]+ (billion|million)?(?=.*revenue)", article_text, re.IGNORECASE),
            "Net Income": re.search(r"\$[\d.,]+ (billion|million)?(?=.*net income)", article_text, re.IGNORECASE),
            "EPS": re.search(r"\$[\d.,]+(?=.*EPS)", article_text, re.IGNORECASE),
        }

        extracted_data = {
            "Measure": [],
            "Value": [],
        }

        for measure, match in measures.items():
            if match:
                extracted_data["Measure"].append(measure)
                extracted_data["Value"].append(match.group(0))
            else:
                extracted_data["Measure"].append(measure)
                extracted_data["Value"].append("Not found")

        df = pd.DataFrame(extracted_data)

        with right_col:
            st.markdown("### Extracted Financial Data")
            st.table(df)

    else:
        with right_col:
            st.markdown("### Extracted Financial Data")
            st.info("Enter an article and click **Extract** to see results.")
