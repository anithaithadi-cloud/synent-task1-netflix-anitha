import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('netflix_titles.csv')

# Movies vs TV Shows
df['type'].value_counts().plot(kind='bar')
plt.title('Movies vs TV Shows')
plt.savefig('movies_vs_tv.png')
plt.clf()

# Top Countries
df['country'].value_counts().head(10).plot(kind='bar')
plt.title('Top Countries')
plt.savefig('top_countries.png')
plt.clf()

# Year Trend
df['year'] = df['date_added'].str[-4:]
df['year'].value_counts().sort_index().plot(kind='line')
plt.title('Content Added Over Years')
plt.savefig('year_trend.png')
