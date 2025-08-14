
import openai
from secret_key import openai_key
import pandas as pd
import json

def get_prompt_financial():
    return '''Please retrieve company name, revenue, net income and earnings per share (a.k.a. EPS)
    from the following news article. If you can't find the information from this article 
    then return "". Do not make things up.    
    Then retrieve a stock symbol corresponding to that company. For this you can use
    your general knowledge (it doesn't have to be from this article). Always return your
    response as a valid JSON string. The format of that string should be this, 
    {
        "Company Name": "Walmart",
        "Stock Symbol": "WMT",
        "Revenue": "12.34 million",
        "Net Income": "34.78 million",
        "EPS": "2.1 $"
    }
    News Article:
    ============

    '''


def extract_financial_data(text):
    openai.api_key = openai_key
    prompt = get_prompt_financial() + text
    response = openai.ChatCompletion.create(
        temperature=0.0,
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt}
        ])
    content = response["choices"][0]["message"]["content"]
    print(content)

    try:
        data = json.loads(content)
        return pd.DataFrame(data.items(), columns=['Measure', 'Value'])
    except json.decoder.JSONDecodeError:
        print("Error decoding JSON. Please check the response format.")
        return pd.DataFrame({
            'Measure': ['Company Name', 'Stock Symbol', 'Revenue', 'Net Income', 'EPS'],
            'Value': ['', '', '', '', '']
        })


if __name__ == "__main__":
    article_text = '''
    Tesla’s second quarter earnings signaled the company continues to go through a difficult patch, 
    with both revenue and adjusted earnings per share missing the average Wall Street estimates. 
    Revenue was $22.5 billion, down approximately 12% year over year, the sharpest decline in at 
    least a decade. Adjusted earnings per share was 40 cents, down from 52 cents a year ago. Analysts, 
    on average, had forecast revenue between $22.62 billion and $22.64 billion and adjusted EPS of 
    $0.41 to $0.42 per share, with Tesla below the midpoint on each.
    '''
    df = extract_financial_data(article_text)
    print(df.to_string())


