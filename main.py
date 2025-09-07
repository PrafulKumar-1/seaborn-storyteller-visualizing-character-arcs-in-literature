import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Synthetic data for character development across novels
data = {
    'Novel': ['Novel A'] * 10 + ['Novel B'] * 10 + ['Novel C'] * 10,
    'Character': ['Character X'] * 10 + ['Character Y'] * 10 + ['Character Z'] * 10,
    'Chapter': list(range(1, 11)) * 3,
    'Development': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] +
                   [10, 9, 8, 7, 6, 5, 4, 3, 2, 1] +
                   [1, 3, 2, 4, 5, 7, 6, 8, 9, 10]
}

df = pd.DataFrame(data)

# Create a line plot showing character development across chapters for each novel
plt.figure(figsize=(12, 6))
sns.lineplot(x='Chapter', y='Development', hue='Character', style='Novel', data=df, marker='o')
plt.title('Character Development Across Novels')
plt.xlabel('Chapter Number')
plt.ylabel('Character Development Score')
plt.legend(title='Novel & Character')
plt.grid(True)
plt.tight_layout()
plt.show()

# Create a box plot to compare the distribution of character development scores across novels
plt.figure(figsize=(8, 6))
sns.boxplot(x='Novel', y='Development', data=df)
plt.title('Distribution of Character Development Scores by Novel')
plt.xlabel('Novel')
plt.ylabel('Character Development Score')
plt.grid(True)
plt.tight_layout()
plt.show()

# Create a bar plot showing the average character development score for each character
avg_development = df.groupby('Character')['Development'].mean().reset_index()
plt.figure(figsize=(8, 6))
sns.barplot(x='Character', y='Development', data=avg_development)
plt.title('Average Character Development Score by Character')
plt.xlabel('Character')
plt.ylabel('Average Development Score')
plt.grid(True)
plt.tight_layout()
plt.show()