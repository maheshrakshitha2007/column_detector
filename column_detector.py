#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
from column_detector import detect_column_types


# In[2]:


def visualize(df):
    """
    Automatically generates visualizations based on detected column types.

    Parameters:
    -----------
    df : pandas.DataFrame
        Input DataFrame to visualize
    """

    
    col_types = detect_column_types(df)

  
    for col in col_types['numerical']:
        plt.figure(figsize=(6,4))
        plt.title(f"Histogram of {col}")
        sns.histplot(df[col], kde=True)
        plt.show()

        plt.figure(figsize=(6,4))
        plt.title(f"Boxplot of {col}")
        sns.boxplot(x=df[col])
        plt.show()

   
    for col in col_types['categorical']:
        plt.figure(figsize=(6,4))
        plt.title(f"Count Plot of {col}")
        sns.countplot(x=df[col])
        plt.xticks(rotation=30)
        plt.show()

   
    for col in col_types['text']:
        text_data = " ".join(df[col].dropna().astype(str))
        wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text_data)

        plt.figure(figsize=(8,4))
        plt.title(f"WordCloud for {col}")
        plt.imshow(wordcloud, interpolation='bilinear')
        plt.axis('off')
        plt.show()


# In[3]:


data = {
    'Age': [23, 45, 31, 22, 35, 30, 28, 40, 25, 36],
    'Gender': ['Male', 'Female', 'Female', 'Male', 'Female', 'Male', 'Female', 'Male', 'Female', 'Female'],
    'ZIP': [560001, 560002, 560001, 560003, 560002, 560001, 560003, 560002, 560001, 560003],
    'Review': [
        'Good food', 'Excellent service', 'Bad taste', 'Loved it', 'Nice ambience',
        'Tasty and fresh', 'Could be better', 'Loved it', 'Not good', 'Amazing staff'
    ]
}

df = pd.DataFrame(data)
df


# In[6]:


from column_detector import detect_column_types


# In[9]:


from wordcloud import WordCloud


# In[10]:


visualize(df)


# In[8]:


get_ipython().system('pip install wordcloud')



# In[11]:


get_ipython().run_cell_magic('writefile', 'auto_visualizer.py', '\nimport pandas as pd\nimport matplotlib.pyplot as plt\nimport seaborn as sns\nfrom wordcloud import WordCloud\nfrom column_detector import detect_column_types\n\ndef visualize(df):\n    """\n    Automatically generates visualizations based on detected column types.\n    """\n    col_types = detect_column_types(df)\n\n    for col in col_types[\'numerical\']:\n        plt.figure(figsize=(6,4))\n        plt.title(f"Histogram of {col}")\n        sns.histplot(df[col], kde=True)\n        plt.show()\n\n        plt.figure(figsize=(6,4))\n        plt.title(f"Boxplot of {col}")\n        sns.boxplot(x=df[col])\n        plt.show()\n\n    for col in col_types[\'categorical\']:\n        plt.figure(figsize=(6,4))\n        plt.title(f"Count Plot of {col}")\n        sns.countplot(x=df[col])\n        plt.xticks(rotation=30)\n        plt.show()\n\n    for col in col_types[\'text\']:\n        text_data = " ".join(df[col].dropna().astype(str))\n        wordcloud = WordCloud(width=800, height=400, background_color=\'white\').generate(text_data)\n        plt.figure(figsize=(8,4))\n        plt.title(f"WordCloud for {col}")\n        plt.imshow(wordcloud, interpolation=\'bilinear\')\n        plt.axis(\'off\')\n        plt.show()\n')


# In[12]:


from auto_visualizer import visualize

visualize(df)


# In[ ]:




